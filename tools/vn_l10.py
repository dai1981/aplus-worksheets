# -*- coding: utf-8 -*-
"""
Việt Nam / Toán / Lớp 10（SGK Toán 10 Kết nối tri thức với cuộc sống の順）。
Mệnh đề, tập hợp, bất phương trình bậc nhất hai ẩn, hệ thức lượng trong tam giác, vectơ, tích vô hướng,
số đặc trưng của mẫu số liệu, hàm số bậc hai, dấu tam thức bậc hai, tọa độ và đường thẳng, đường tròn và conic,
đại số tổ hợp, nhị thức Newton, xác suất cổ điển。区間は [2; 5)、ベクトルは <span class='vec'>AB</span>。
"""
import math
from fractions import Fraction as Fr
from vn_hs import (M, U, S, bank, mkn, ri, ch, name, two_names, num, cap, pic, sn, par, fq, dz, pw, sup, poly, terms,
                   lin, rt, surd, sqrt_s, R_sample, MINUS, dong, deg, plot)
from vn_l8 import TRIPLES, show
from vn_l7 import fx


def vec(s):
    return "<span class='vec'>%s</span>" % s


def C_(n, k):
    return "C<sub>%d</sub><sup>%d</sup>" % (n, k)


def A_(n, k):
    return "A<sub>%d</sub><sup>%d</sup>" % (n, k)


def pt(x, y):
    return "(%s; %s)" % (sn(x), sn(y))


def iv(a, b, lc="[", rc="]"):
    A = "−∞" if a is None else sn(a)
    B = "+∞" if b is None else sn(b)
    if a is None:
        lc = "("
    if b is None:
        rc = ")"
    return "%s%s; %s%s" % (lc, A, B, rc)


# ------------------------------------------------------------ 1. Mệnh đề
NEG = {"&gt;": "≤", "&lt;": "≥", "≥": "&lt;", "≤": "&gt;", "=": "≠", "≠": "="}


def m_menh_de():
    k = ri(0, 3)
    if k == 0:
        a = ri(-9, 9)
        rel = ch(["&gt;", "≥", "&lt;", "≠"])
        q = ch(["∀", "∃"])
        other = "∃" if q == "∀" else "∀"
        e = poly([1, 0, a])
        st = "%sx ∈ ℝ, %s %s 0" % (q, e, rel)
        good = "%sx ∈ ℝ, %s %s 0" % (other, e, NEG[rel])
        return M("Phủ định của mệnh đề «%s» là" % st, good, ["%sx ∈ ℝ, %s %s 0" % (q, e, NEG[rel]), "%sx ∈ ℝ, %s %s 0" % (other, e, rel), "%sx ∉ ℝ, %s %s 0" % (q, e, rel)],
                 "Đổi ∀ thành ∃ (∃ thành ∀) và phủ định tính chất: «%s» thành «%s»." % (rel, NEG[rel]))
    if k == 1:
        n = ri(2, 99)
        prop, test = ch([("là số nguyên tố", lambda x: x > 1 and all(x % d for d in range(2, int(x ** 0.5) + 1))), ("chia hết cho 3", lambda x: x % 3 == 0),
                         ("là số chính phương", lambda x: int(math.isqrt(x)) ** 2 == x), ("chia hết cho 4", lambda x: x % 4 == 0)])
        v = test(n)
        neg = prop.replace("là", "không là", 1) if prop.startswith("là") else "không " + prop
        return M("Cho mệnh đề P: «%d %s». Mệnh đề phủ định của P và tính đúng sai của nó là" % (n, prop), "«%d %s», mệnh đề %s" % (n, neg, "sai" if v else "đúng"),
                 ["«%d %s», mệnh đề %s" % (n, neg, "đúng" if v else "sai"), "«%d %s», mệnh đề %s" % (n, prop, "sai" if v else "đúng"), "«%d %s», mệnh đề %s" % (n, prop, "đúng" if v else "sai")],
                 "P %s nên phủ định của P %s." % ("đúng" if v else "sai", "sai" if v else "đúng"))
    if k == 2:
        a = ri(2, 9)
        b = a * ri(2, 4)
        st = "Nếu n chia hết cho %d thì n chia hết cho %d" % (b, a)
        return M("Mệnh đề đảo của mệnh đề «%s» là" % st, "«Nếu n chia hết cho %d thì n chia hết cho %d»" % (a, b),
                 ["«Nếu n không chia hết cho %d thì n không chia hết cho %d»" % (b, a), "«n chia hết cho %d và n chia hết cho %d»" % (b, a), "«Nếu n chia hết cho %d thì n không chia hết cho %d»" % (b, a)],
                 "Mệnh đề đảo của «P ⇒ Q» là «Q ⇒ P». Mệnh đề gốc đúng, mệnh đề đảo sai (ví dụ n = %d)." % a)
    x = ri(-9, 9)
    a = ri(-9, 9)
    rel = ch(["&gt;", "&lt;", "="])
    val = {"&gt;": x * x > a, "&lt;": x * x < a, "=": x * x == a}[rel]
    return M("Với x = %s, mệnh đề chứa biến «x² %s %s» trở thành mệnh đề" % (sn(x), rel, sn(a)), "Đúng" if val else "Sai", ["Sai" if val else "Đúng", "Không phải mệnh đề", "Vừa đúng vừa sai"],
             "%s² = %d %s %s." % (par(x), x * x, rel if val else NEG[rel], sn(a)))


# ------------------------------------------------------------ 2. Tập hợp
def m_tap_hop10():
    k = ri(0, 3)
    if k == 0:
        A = sorted(R_sample(range(1, 15), ri(4, 6)))
        B = sorted(R_sample(range(1, 15), ri(4, 6)))
        op = ch(["∩", "∪", "\\"])
        if op == "∩":
            r = sorted(set(A) & set(B))
        elif op == "∪":
            r = sorted(set(A) | set(B))
        else:
            r = sorted(set(A) - set(B))
            op = "∖"
        if not r:
            return None
        J = lambda xs: "{" + "; ".join(str(x) for x in xs) + "}" if xs else "∅"
        others = [sorted(set(A) & set(B)), sorted(set(A) | set(B)), sorted(set(A) - set(B)), sorted(set(B) - set(A))]
        return M("Cho A = %s, B = %s. Tìm A %s B." % (J(A), J(B), op), J(r), [J(x) for x in others if x != r],
                 {"∩": "Giao: phần tử thuộc cả A và B.", "∪": "Hợp: phần tử thuộc A hoặc B.", "∖": "Hiệu A ∖ B: phần tử thuộc A nhưng không thuộc B."}[op])
    if k == 1:
        a, b, c, d = sorted(R_sample(range(-9, 10), 4))
        op = ch(["∩", "∪"])
        if ri(0, 1):
            A, B = (a, c), (b, d)
        else:
            A, B = (a, d), (b, c)
        lA, rA, lB, rB = ch(["[", "("]), ch(["]", ")"]), ch(["[", "("]), ch(["]", ")"])
        if op == "∩":
            lo = max(A[0], B[0])
            hi = min(A[1], B[1])
            lc = lA if A[0] > B[0] else lB
            rc = rA if A[1] < B[1] else rB
        else:
            lo = min(A[0], B[0])
            hi = max(A[1], B[1])
            lc = lA if A[0] < B[0] else lB
            rc = rA if A[1] > B[1] else rB
        good = iv(lo, hi, lc, rc)
        return M("Cho A = %s, B = %s. Tìm A %s B." % (iv(A[0], A[1], lA, rA), iv(B[0], B[1], lB, rB), op), good,
                 [iv(lo, hi, "[" if lc == "(" else "(", rc), iv(lo, hi, lc, "]" if rc == ")" else ")"), iv(min(A[0], B[0]), max(A[1], B[1]), lc, rc) if op == "∩" else iv(max(A[0], B[0]), min(A[1], B[1]), lc, rc)],
                 "Biểu diễn hai tập hợp trên trục số rồi lấy phần %s." % ("chung" if op == "∩" else "thuộc ít nhất một tập"))
    if k == 2:
        n = ri(2, 7)
        return M("Một tập hợp có %d phần tử thì có bao nhiêu tập hợp con?" % n, num(2 ** n), [num(2 * n), num(n * n), num(2 ** n - 1)], "Số tập con của tập có n phần tử là 2ⁿ = %d." % 2 ** n)
    a, b = ri(5, 25), ri(5, 25)
    c = ri(1, min(a, b) - 1)
    return M("Lớp 10A có %d bạn thích bóng đá, %d bạn thích cầu lông, %d bạn thích cả hai môn; mỗi bạn thích ít nhất một môn. Lớp có bao nhiêu học sinh?" % (a, b, c), num(a + b - c),
             [num(a + b), num(a + b + c), num(a + b - 2 * c)], "|A ∪ B| = |A| + |B| − |A ∩ B| = %d + %d − %d = %d." % (a, b, c, a + b - c))


MD10 = [("Câu nào sau đây là mệnh đề?", "«Hà Nội là thủ đô của Việt Nam»", ["«Bạn có khỏe không?»", "«Hôm nay trời đẹp quá!»", "«x + 2 = 5»"], "Mệnh đề là câu khẳng định có tính đúng hoặc sai xác định."),
        ("Mệnh đề «P ⇒ Q» sai khi nào?", "P đúng và Q sai", ["P sai và Q đúng", "P sai và Q sai", "P đúng và Q đúng"], "P ⇒ Q chỉ sai khi P đúng, Q sai."),
        ("Mệnh đề «P ⇔ Q» đúng khi nào?", "P và Q cùng đúng hoặc cùng sai", ["P đúng, Q sai", "P sai, Q đúng", "Chỉ khi P đúng"], "Hai mệnh đề tương đương có cùng tính đúng sai."),
        ("Kí hiệu ∀ đọc là", "Với mọi", ["Tồn tại", "Thuộc", "Tương đương"], "∀: với mọi; ∃: tồn tại."),
        ("Tập hợp ℝ ∖ ℚ là tập hợp các số", "Vô tỉ", ["Nguyên", "Tự nhiên", "Hữu tỉ"], "Số thực không hữu tỉ là số vô tỉ."),
        ("Tập hợp nào là tập rỗng?", "{x ∈ ℝ | x² + 1 = 0}", ["{x ∈ ℝ | x² − 1 = 0}", "{x ∈ ℕ | x &lt; 1}", "{0}"], "x² + 1 = 0 vô nghiệm trên ℝ."),
        ("A ⊂ B nghĩa là", "Mọi phần tử của A đều thuộc B", ["Mọi phần tử của B đều thuộc A", "A và B không có phần tử chung", "A có nhiều phần tử hơn B"], "Định nghĩa tập con.")]


def u1():
    return U("menh-de", "S",
             "Thiết lập và phát biểu các mệnh đề toán học: mệnh đề phủ định, mệnh đề đảo, mệnh đề tương đương, mệnh đề có chứa kí hiệu ∀, ∃; xác định tính đúng sai của mệnh đề.",
             "Mệnh đề toán học", "Mệnh đề",
             "Phiếu bài tập Toán 10: mệnh đề, mệnh đề chứa biến, phủ định, mệnh đề đảo, kéo theo, tương đương, kí hiệu với mọi và tồn tại. 100 câu có đáp án.",
             "Phủ định: đổi ∀ ↔ ∃ và phủ định tính chất", "P ⇒ Q chỉ sai khi P đúng và Q sai.",
             ["Mệnh đề là câu khẳng định đúng hoặc sai; câu hỏi, câu cảm thán không phải mệnh đề.",
              "Phủ định của «∀x, P(x)» là «∃x, không P(x)»; phủ định của «∃x, P(x)» là «∀x, không P(x)».",
              "Mệnh đề đảo của P ⇒ Q là Q ⇒ P; P ⇔ Q đúng khi cả P ⇒ Q và Q ⇒ P đều đúng."],
             [("Phủ định «∀x ∈ ℝ, x² ≥ 0»", ["Đổi ∀ thành ∃, ≥ thành &lt;."], "«∃x ∈ ℝ, x² &lt; 0»."),
              ("Mệnh đề đảo của «Nếu tam giác đều thì tam giác cân»", ["Đổi chỗ giả thiết và kết luận."], "«Nếu tam giác cân thì tam giác đều» (sai).")],
             [("Phủ định của &gt; là &lt;", "Phủ định của &gt; là ≤."),
              ("Giữ nguyên ∀ khi phủ định", "Phải đổi ∀ thành ∃.")],
             [("Mệnh đề chứa biến là gì?", "Câu chứa biến, chưa có tính đúng sai cho đến khi thay giá trị cụ thể."),
              ("Điều kiện cần và đủ là gì?", "P là điều kiện cần và đủ để có Q khi P ⇔ Q đúng.")],
             [S("Mệnh đề, mệnh đề chứa biến", (mkn(bank(MD10[:4]), "md10a"), 4), (mkn(m_menh_de, "menh_de"), 16)),
              S("Mệnh đề phủ định", (mkn(m_menh_de, "menh_de"), 20)),
              S("Mệnh đề đảo, tương đương", (mkn(m_menh_de, "menh_de"), 20)),
              S("Luyện tập", (mkn(m_menh_de, "menh_de"), 20)),
              S("Luyện tập chung", (mkn(m_menh_de, "menh_de"), 20))])


def u2():
    return U("tap-hop-va-cac-phep-toan-tren-tap-hop", "S",
             "Nhận biết tập con, hai tập hợp bằng nhau, tập rỗng; thực hiện phép toán giao, hợp, hiệu, phần bù; các tập con của ℝ (khoảng, đoạn, nửa khoảng); giải bài toán dùng biểu đồ Ven.",
             "Tập hợp và các phép toán trên tập hợp", "Tập hợp",
             "Phiếu bài tập Toán 10: tập con, giao, hợp, hiệu, phần bù, khoảng, đoạn, nửa khoảng trên trục số, biểu đồ Ven. 100 câu có đáp án.",
             "A ∩ B: phần chung; A ∪ B: gộp lại", "|A ∪ B| = |A| + |B| − |A ∩ B|.",
             ["Giao A ∩ B gồm các phần tử thuộc cả A và B; hợp A ∪ B gồm các phần tử thuộc A hoặc B.",
              "Hiệu A ∖ B gồm các phần tử thuộc A mà không thuộc B.",
              "Với khoảng, đoạn: biểu diễn trên trục số, chú ý dấu ngoặc tròn (không lấy) và ngoặc vuông (có lấy)."],
             [("A = [1; 5), B = (3; 7]. A ∩ B", ["Phần chung từ 3 đến 5."], "(3; 5)."),
              ("Tập 3 phần tử có bao nhiêu tập con?", ["2³."], "8.")],
             [("Lấy cả đầu mút có ngoặc tròn", "Ngoặc tròn nghĩa là không lấy đầu mút đó."),
              ("Quên trừ phần chung khi đếm", "Dùng |A ∪ B| = |A| + |B| − |A ∩ B|.")],
             [("Tập rỗng có phải tập con của mọi tập không?", "Có, ∅ ⊂ A với mọi tập A."),
              ("Biểu đồ Ven dùng để làm gì?", "Minh họa quan hệ giữa các tập hợp, giúp đếm phần tử.")],
             [S("Tập con, tập rỗng", (mkn(bank(MD10[4:]), "md10b"), 3), (mkn(m_tap_hop10, "tap_hop10"), 17)),
              S("Giao, hợp, hiệu", (mkn(m_tap_hop10, "tap_hop10"), 20)),
              S("Khoảng, đoạn, nửa khoảng", (mkn(m_tap_hop10, "tap_hop10"), 20)),
              S("Biểu đồ Ven", (mkn(m_tap_hop10, "tap_hop10"), 20)),
              S("Luyện tập chung", (mkn(m_tap_hop10, "tap_hop10"), 20))])


# ------------------------------------------------------------ 3. Bất phương trình bậc nhất hai ẩn
def m_bpt2():
    k = ri(0, 2)
    a, b, c = ri(-5, 5), ri(-5, 5), ri(-10, 10)
    if a == 0 or b == 0:
        return None
    rel = ch(["&gt;", "&lt;", "≥", "≤"])
    test = {"&gt;": lambda v: v > c, "&lt;": lambda v: v < c, "≥": lambda v: v >= c, "≤": lambda v: v <= c}[rel]
    if k == 0:
        pts = [(ri(-5, 5), ri(-5, 5)) for _ in range(12)]
        good = [p for p in pts if test(a * p[0] + b * p[1])]
        bad = [p for p in pts if not test(a * p[0] + b * p[1])]
        if not good or len(set(bad)) < 3:
            return None
        g = good[0]
        bs = list(dict.fromkeys(bad))[:3]
        return M("Điểm nào sau đây thuộc miền nghiệm của bất phương trình %s %s %s?" % (terms([(a, "x"), (b, "y")]), rel, sn(c)), pt(*g), [pt(*p) for p in bs],
                 "Thay tọa độ: %s · %s + %s · %s = %s thỏa mãn." % (sn(a), par(g[0]), sn(b), par(g[1]), sn(a * g[0] + b * g[1])))
    if k == 1:
        p_, q_ = ri(1, 9), ri(1, 9)
        V = [(0, 0), (ri(2, 8), 0), (ri(1, 6), ri(2, 8)), (0, ri(2, 8))]
        vals = [p_ * x + q_ * y for x, y in V]
        best = max(vals)
        return M("Miền nghiệm của một hệ bất phương trình là tứ giác có các đỉnh %s. Giá trị lớn nhất của F = %s trên miền đó là" % (", ".join(pt(*v) for v in V), terms([(p_, "x"), (q_, "y")])),
                 num(best), [num(v) for v in sorted(set(vals)) if v != best] + [num(best + p_)], "Giá trị lớn nhất đạt tại một đỉnh: tính F tại các đỉnh rồi so sánh: %s." % ", ".join(num(v) for v in vals))
    x0, y0 = ri(-5, 5), ri(-5, 5)
    v = a * x0 + b * y0
    return M("Cặp số %s là nghiệm của bất phương trình nào sau đây?" % pt(x0, y0), "%s %s %s" % (terms([(a, "x"), (b, "y")]), "≤", sn(v)),
             ["%s %s %s" % (terms([(a, "x"), (b, "y")]), "&gt;", sn(v)), "%s %s %s" % (terms([(a, "x"), (b, "y")]), "&lt;", sn(v)), "%s %s %s" % (terms([(a, "x"), (b, "y")]), "≥", sn(v + 1))],
             "Thay vào: %s · %s + %s · %s = %s." % (sn(a), par(x0), sn(b), par(y0), sn(v)))


def u3():
    return U("bat-phuong-trinh-bac-nhat-hai-an", "S",
             "Nhận biết bất phương trình và hệ bất phương trình bậc nhất hai ẩn; nghiệm và miền nghiệm; tìm giá trị lớn nhất, nhỏ nhất của biểu thức F = ax + by trên miền đa giác; vận dụng vào bài toán thực tiễn.",
             "Bất phương trình và hệ bất phương trình bậc nhất hai ẩn", "Bất phương trình bậc nhất hai ẩn",
             "Phiếu bài tập Toán 10: bất phương trình bậc nhất hai ẩn, miền nghiệm, hệ bất phương trình, giá trị lớn nhất của F = ax + by. 100 câu có đáp án.",
             "Thay tọa độ điểm để kiểm tra miền nghiệm", "GTLN, GTNN của F = ax + by đạt tại các đỉnh của miền đa giác.",
             ["Điểm (x₀; y₀) thuộc miền nghiệm khi thay vào bất phương trình được mệnh đề đúng.",
              "Vẽ đường thẳng ax + by = c, lấy một điểm thử (thường là O) để xác định nửa mặt phẳng.",
              "Miền nghiệm của hệ là đa giác: F = ax + by đạt GTLN, GTNN tại các đỉnh."],
             [("(1; 2) và 2x + y &lt; 5?", ["2 + 2 = 4 &lt; 5."], "Thuộc."),
              ("F = 3x + 2y tại (0;0), (4;0), (2;3), (0;4)", ["0; 12; 12; 8."], "GTLN bằng 12.")],
             [("Thử điểm nằm trên đường thẳng khi dấu là &lt;", "Điểm trên đường thẳng không thỏa dấu &lt; (bất đẳng thức chặt)."),
              ("Chỉ tính F tại một đỉnh", "Phải so sánh F tại tất cả các đỉnh.")],
             [("Bài toán nào trong thực tế dùng đến?", "Lập kế hoạch sản xuất để lãi nhiều nhất, khẩu phần ăn rẻ nhất…"),
              ("Vì sao GTLN đạt tại đỉnh?", "Vì F tăng đều theo một hướng, nên đạt cực trị ở góc của miền đa giác.")],
             [S("Nghiệm của bất phương trình", (mkn(m_bpt2, "bpt2"), 20)),
              S("Miền nghiệm", (mkn(m_bpt2, "bpt2"), 20)),
              S("Giá trị lớn nhất trên miền", (mkn(m_bpt2, "bpt2"), 20)),
              S("Luyện tập", (mkn(m_bpt2, "bpt2"), 20)),
              S("Luyện tập chung", (mkn(m_bpt2, "bpt2"), 20))])


# ------------------------------------------------------------ 4. Hệ thức lượng
GTLG = {0: ("0", "1", "0"), 30: ("1/2", "√3/2", "√3/3"), 45: ("√2/2", "√2/2", "1"), 60: ("√3/2", "1/2", "√3"), 90: ("1", "0", "không xác định"),
        120: ("√3/2", "−1/2", "−√3"), 135: ("√2/2", "−√2/2", "−1"), 150: ("1/2", "−√3/2", "−√3/3"), 180: ("0", "−1", "0")}


def th(s):
    neg = s.startswith("−")
    t = s.lstrip("−")
    if "/" in t:
        a, b = t.split("/")
        t = fx(a, b)
    return ("−" if neg else "") + t


def m_he_thuc10():
    k = ri(0, 4)
    if k == 0:
        g = ch(list(GTLG))
        i = ri(0, 2)
        fn = ["sin", "cos", "tan"][i]
        v = GTLG[g][i]
        if v == "không xác định":
            return None
        allv = sorted({x for t in GTLG.values() for x in t if x != "không xác định"} - {v})
        return M("Giá trị của %s %d° là" % (fn, g), th(v), [th(x) for x in R_sample(allv, 6)], "Bảng giá trị lượng giác: %s %d° = %s." % (fn, g, th(v)))
    if k == 1:
        a, b = ri(2, 10), ri(2, 10)
        C = ch([60, 120])
        c2 = a * a + b * b - a * b * (1 if C == 60 else -1)
        return M("Tam giác ABC có BC = %d, CA = %d, góc C = %d°. Tính AB." % (a, b, C), sqrt_s(c2), [sqrt_s(a * a + b * b), sqrt_s(a * a + b * b + (a * b if C == 60 else -a * b)), num(abs(a - b)) if a != b else num(a + 1)],
                 "Định lí côsin: AB² = %d² + %d² − 2 · %d · %d · cos %d° = %d." % (a, b, a, b, C, c2))
    if k == 2:
        a, b = ri(2, 12), ri(2, 12)
        C = ch([30, 150, 90])
        S_ = Fr(a * b, 4) if C != 90 else Fr(a * b, 2)
        return M("Tam giác ABC có CA = %d cm, CB = %d cm, góc C = %d°. Tính diện tích tam giác." % (a, b, C), "%s cm²" % show(S_),
                 ["%s cm²" % show(x) for x in (Fr(a * b, 2) if C != 90 else Fr(a * b, 4), a * b, S_ + 1)], "S = 1/2 · CA · CB · sin C = 1/2 · %d · %d · sin %d° = %s cm²." % (a, b, C, show(S_)))
    if k == 3:
        a = ri(2, 15)
        A = ch([30, 150, 90])
        R = a if A in (30, 150) else Fr(a, 2)
        return M("Tam giác ABC có BC = %d cm, góc A = %d°. Bán kính đường tròn ngoại tiếp tam giác là" % (a, A), "%s cm" % show(R), ["%s cm" % show(x) for x in (2 * a, Fr(a, 2) if A != 90 else a, R + 1)],
                 "Định lí sin: BC/sin A = 2R ⇒ R = %d : (2 sin %d°) = %s cm." % (a, A, show(R)))
    a, b, c = ch(TRIPLES)
    return M("Tam giác có ba cạnh %d, %d, %d. Góc lớn nhất của tam giác bằng" % (a, b, c), "90°", ["60°", "120°", "45°"], "Vì %d² + %d² = %d² nên tam giác vuông, góc lớn nhất bằng 90°." % (a, b, c))


def u4():
    return U("he-thuc-luong-trong-tam-giac", "H",
             "Nhận biết giá trị lượng giác của một góc từ 0° đến 180°; định lí côsin, định lí sin; công thức tính diện tích tam giác; giải tam giác và ứng dụng thực tế.",
             "Giá trị lượng giác. Định lí côsin, định lí sin", "Hệ thức lượng trong tam giác",
             "Phiếu bài tập Toán 10: giá trị lượng giác góc từ 0° đến 180°, định lí côsin, định lí sin, diện tích tam giác, bán kính đường tròn ngoại tiếp. 100 câu có đáp án.",
             "a² = b² + c² − 2bc cos A", "a/sin A = 2R; S = 1/2 ab sin C.",
             ["sin(180° − α) = sin α; cos(180° − α) = −cos α.",
              "Định lí côsin: a² = b² + c² − 2bc cos A; định lí sin: a/sin A = b/sin B = c/sin C = 2R.",
              "Diện tích: S = 1/2 ab sin C."],
             [("a = 3, b = 5, C = 120°", ["c² = 9 + 25 + 15 = 49."], "c = 7."),
              ("BC = 6, A = 30°", ["2R = 6 : 1/2 = 12."], "R = 6.")],
             [("cos 120° = 1/2", "cos 120° = −1/2 (góc tù có côsin âm)."),
              ("Quên hệ số 1/2 trong công thức diện tích", "S = 1/2 · a · b · sin C.")],
             [("Giải tam giác là gì?", "Tìm các cạnh và góc còn lại khi biết một số yếu tố."),
              ("Đo khoảng cách không đến được thế nào?", "Đo một cạnh và hai góc rồi dùng định lí sin.")],
             [S("Giá trị lượng giác", (mkn(m_he_thuc10, "he_thuc10"), 20)),
              S("Định lí côsin", (mkn(m_he_thuc10, "he_thuc10"), 20)),
              S("Định lí sin", (mkn(m_he_thuc10, "he_thuc10"), 20)),
              S("Diện tích tam giác", (mkn(m_he_thuc10, "he_thuc10"), 20)),
              S("Luyện tập chung", (mkn(m_he_thuc10, "he_thuc10"), 20))])


# ------------------------------------------------------------ 5–6. Vectơ, tích vô hướng
def m_vecto():
    k = ri(0, 3)
    if k == 0:
        P = R_sample("ABCDMN", 3)
        return M("Với ba điểm %s, %s, %s bất kì, %s + %s bằng" % (P[0], P[1], P[2], vec(P[0] + P[1]), vec(P[1] + P[2])), vec(P[0] + P[2]),
                 [vec(P[2] + P[0]), vec(P[1] + P[1]) if False else vec(P[0] + P[1]), vec(P[2] + P[1])], "Quy tắc ba điểm: %s + %s = %s." % (vec(P[0] + P[1]), vec(P[1] + P[2]), vec(P[0] + P[2])))
    a, b = (ri(-6, 6), ri(-6, 6)), (ri(-6, 6), ri(-6, 6))
    if k == 1:
        m, n = ri(-3, 3), ri(-3, 3)
        if m == 0 or n == 0:
            return None
        r = (m * a[0] + n * b[0], m * a[1] + n * b[1])
        return M("Cho %s = %s, %s = %s. Tọa độ của vectơ %s là" % (vec("a"), pt(*a), vec("b"), pt(*b), terms([(m, vec("a")), (n, vec("b"))])), pt(*r),
                 [pt(m * a[0] - n * b[0], m * a[1] - n * b[1]), pt(a[0] + b[0], a[1] + b[1]), pt(r[1], r[0]) if r[0] != r[1] else pt(r[0] + 1, r[1])], "Nhân từng tọa độ rồi cộng: %s." % pt(*r))
    if k == 2:
        x, y = ch(TRIPLES)[:2]
        x, y = x * ch([1, -1]), y * ch([1, -1])
        return M("Cho %s = %s. Độ dài của vectơ %s là" % (vec("u"), pt(x, y), vec("u")), num(int(math.hypot(x, y))), [num(abs(x) + abs(y)), num(x * x + y * y), num(int(math.hypot(x, y)) + 1)],
                 "|%s| = √(%d + %d) = %d." % (vec("u"), x * x, y * y, int(math.hypot(x, y))))
    A, B = (ri(-6, 6), ri(-6, 6)), (ri(-6, 6), ri(-6, 6))
    if A == B:
        return None
    return M("Cho A%s, B%s. Tọa độ của vectơ %s là" % (pt(*A), pt(*B), vec("AB")), pt(B[0] - A[0], B[1] - A[1]), [pt(A[0] - B[0], A[1] - B[1]), pt(A[0] + B[0], A[1] + B[1]), pt(B[1] - A[1], B[0] - A[0])],
             "%s = (x_B − x_A; y_B − y_A) = %s." % (vec("AB"), pt(B[0] - A[0], B[1] - A[1])))


def m_vo_huong():
    k = ri(0, 2)
    a, b = (ri(-6, 6), ri(-6, 6)), (ri(-6, 6), ri(-6, 6))
    if k == 0:
        d = a[0] * b[0] + a[1] * b[1]
        return M("Cho %s = %s, %s = %s. Tính %s · %s." % (vec("a"), pt(*a), vec("b"), pt(*b), vec("a"), vec("b")), sn(d), [sn(a[0] * b[1] + a[1] * b[0]), sn(-d) if d else sn(1), pt(a[0] * b[0], a[1] * b[1])],
                 "a · b = x₁x₂ + y₁y₂ = %s." % sn(d))
    if k == 1:
        x1, y1 = ri(-5, 5), ri(1, 5)
        if x1 == 0:
            return None
        m = Fr(-x1 * ri(1, 4), y1)
        # a = (x1; y1), b = (k; m) ⊥ : x1 k + y1 m = 0
        kk = Fr(-y1 * m, x1)
        if kk.denominator != 1 or m.denominator != 1:
            return None
        return M("Cho %s = %s, %s = (%s; m). Tìm m để %s ⊥ %s." % (vec("a"), pt(x1, y1), vec("b"), sn(kk), vec("a"), vec("b")), "m = %s" % sn(m),
                 ["m = %s" % sn(x) for x in (-m, Fr(y1 * kk, x1) if Fr(y1 * kk, x1) != m else m + 1, m + 1)], "a ⊥ b ⇔ a · b = 0: %s · %s + %s · m = 0 ⇒ m = %s." % (sn(x1), par(kk), sn(y1), sn(m)))
    pairs = [((1, 0), (1, 1), 45), ((1, 0), (0, 1), 90), ((1, 1), (-1, 1), 90), ((1, 0), (-1, 0), 180), ((2, 0), (-1, 1), 135), ((0, 3), (2, 2), 45), ((3, 0), (-2, 2), 135), ((1, 1), (2, 2), 0)]
    a, b, ang = ch(pairs)
    s1, s2 = ri(1, 3), ri(1, 3)
    a, b = (a[0] * s1, a[1] * s1), (b[0] * s2, b[1] * s2)
    return M("Góc giữa hai vectơ %s = %s và %s = %s bằng" % (vec("a"), pt(*a), vec("b"), pt(*b)), "%d°" % ang, ["%d°" % x for x in (0, 45, 90, 135, 180) if x != ang][:3],
             "cos(a, b) = a · b / (|a| · |b|) ⇒ góc = %d°." % ang)


def u5():
    return U("vecto-tong-hieu-tich-voi-mot-so", "H",
             "Nhận biết vectơ, vectơ bằng nhau, vectơ-không; tổng và hiệu hai vectơ, quy tắc ba điểm, quy tắc hình bình hành; tích của vectơ với một số; tọa độ của vectơ.",
             "Vectơ: tổng, hiệu, tích với một số", "Vectơ",
             "Phiếu bài tập Toán 10: vectơ, quy tắc ba điểm, quy tắc hình bình hành, tích của vectơ với một số, tọa độ và độ dài vectơ. 100 câu có đáp án.",
             "AB + BC = AC (quy tắc ba điểm)", "Tọa độ: AB = (x_B − x_A; y_B − y_A).",
             ["Quy tắc ba điểm: AB + BC = AC; quy tắc hình bình hành ABCD: AB + AD = AC.",
              "k · a có cùng hướng với a nếu k &gt; 0, ngược hướng nếu k &lt; 0, độ dài |k| · |a|.",
              "Với a = (x; y): |a| = √(x² + y²); ma + nb tính theo từng tọa độ."],
             [("AB + BC", ["Quy tắc ba điểm."], "AC."),
              ("a = (3; −4), |a|", ["√(9 + 16)."], "5.")],
             [("AB = BA", "Hai vectơ đối nhau: AB = −BA."),
              ("AB = (x_A − x_B; …)", "Lấy điểm cuối trừ điểm đầu.")],
             [("Vectơ khác đoạn thẳng thế nào?", "Vectơ có hướng (điểm đầu, điểm cuối), đoạn thẳng thì không."),
              ("Lực trong vật lí liên quan gì đến vectơ?", "Lực được biểu diễn bằng vectơ; hợp lực là tổng các vectơ lực.")],
             [S("Tổng và hiệu hai vectơ", (mkn(m_vecto, "vecto"), 20)),
              S("Tích của vectơ với một số", (mkn(m_vecto, "vecto"), 20)),
              S("Tọa độ của vectơ", (mkn(m_vecto, "vecto"), 20)),
              S("Độ dài vectơ", (mkn(m_vecto, "vecto"), 20)),
              S("Luyện tập chung", (mkn(m_vecto, "vecto"), 20))])


def u6():
    return U("tich-vo-huong-cua-hai-vecto", "H",
             "Nhận biết góc giữa hai vectơ, tích vô hướng của hai vectơ; biểu thức tọa độ của tích vô hướng; điều kiện vuông góc; ứng dụng tính góc và độ dài.",
             "Tích vô hướng của hai vectơ", "Tích vô hướng",
             "Phiếu bài tập Toán 10: góc giữa hai vectơ, tích vô hướng, biểu thức tọa độ, hai vectơ vuông góc, tính góc. 100 câu có đáp án.",
             "a · b = x₁x₂ + y₁y₂", "a ⊥ b ⇔ a · b = 0; cos(a, b) = a · b / (|a| · |b|).",
             ["a · b = |a| · |b| · cos(a, b).",
              "Theo tọa độ: a · b = x₁x₂ + y₁y₂.",
              "Hai vectơ vuông góc khi tích vô hướng bằng 0."],
             [("a = (2; 3), b = (4; −1)", ["8 − 3."], "a · b = 5."),
              ("a = (1; 2), b = (m; 3) vuông góc", ["m + 6 = 0."], "m = −6.")],
             [("Nhân chéo x₁y₂ + x₂y₁", "Nhân cùng tọa độ: x₁x₂ + y₁y₂."),
              ("Cho tích vô hướng là một vectơ", "Tích vô hướng là một số.")],
             [("Tích vô hướng âm nghĩa là gì?", "Góc giữa hai vectơ là góc tù."),
              ("Công của lực tính thế nào?", "A = F · s · cos α, chính là tích vô hướng của lực và độ dời.")],
             [S("Tích vô hướng theo tọa độ", (mkn(m_vo_huong, "vo_huong"), 20)),
              S("Hai vectơ vuông góc", (mkn(m_vo_huong, "vo_huong"), 20)),
              S("Góc giữa hai vectơ", (mkn(m_vo_huong, "vo_huong"), 20)),
              S("Luyện tập", (mkn(m_vo_huong, "vo_huong"), 20)),
              S("Luyện tập chung", (mkn(m_vo_huong, "vo_huong"), 20))])


# ------------------------------------------------------------ 7. Số đặc trưng
def m_dac_trung():
    k = ri(0, 4)
    n = ch([5, 6, 7, 8, 9])
    xs = sorted(ri(1, 20) for _ in range(n))
    J = "; ".join(str(x) for x in xs)
    sh = R_sample(xs, n)
    Js = "; ".join(str(x) for x in sh)
    if k == 0:
        m = Fr(sum(xs), n)
        return M("Số trung bình của mẫu số liệu %s là" % Js, show(m), [show(x) for x in (median(xs), m + 1, Fr(sum(xs), n - 1))], "x̄ = %d : %d = %s." % (sum(xs), n, show(m)))
    if k == 1:
        md = median(xs)
        return M("Trung vị của mẫu số liệu %s là" % Js, show(md), [show(x) for x in (Fr(sum(xs), n), xs[n // 2 - 1] if n % 2 else xs[n // 2], sh[n // 2]) if x != md] + [show(md + 1)],
                 "Sắp xếp: %s; trung vị là %s." % (J, show(md)))
    if k == 2:
        return M("Khoảng biến thiên của mẫu số liệu %s là" % Js, num(xs[-1] - xs[0]), [num(xs[-1]), num(xs[-1] + xs[0]), num(xs[-1] - xs[1])], "R = %d − %d = %d." % (xs[-1], xs[0], xs[-1] - xs[0]))
    if k == 3:
        q1, q3 = quart(xs)
        return M("Khoảng tứ phân vị của mẫu số liệu %s là" % J, show(q3 - q1), [show(x) for x in (xs[-1] - xs[0], q3, q1, q3 - q1 + 1)], "Q₁ = %s, Q₃ = %s ⇒ Δ_Q = %s." % (show(q1), show(q3), show(q3 - q1)))
    m = ri(3, 12)
    ds = ch([(1, 1, 1, 1), (2, 2, 2, 2), (1, 3, 1, 3), (2, 0, 2, 0), (3, 1, 1, 3)])
    data = sorted([m - ds[0], m + ds[0], m - ds[1], m + ds[1], m - ds[2], m + ds[2], m - ds[3], m + ds[3]])
    var = Fr(sum((x - m) ** 2 for x in data), 8)
    return M("Phương sai của mẫu số liệu %s là" % "; ".join(str(x) for x in data), show(var), [show(x) for x in (Fr(sum((x - m) ** 2 for x in data), 7), var * 2, Fr(sum(abs(x - m) for x in data), 8))],
             "x̄ = %d; s² = trung bình bình phương độ lệch = %s." % (m, show(var)))


def median(xs):
    n = len(xs)
    return Fr(xs[n // 2]) if n % 2 else Fr(xs[n // 2 - 1] + xs[n // 2], 2)


def quart(xs):
    n = len(xs)
    lo = xs[:n // 2]
    hi = xs[(n + 1) // 2:]
    return median(lo), median(hi)


def u7():
    return U("cac-so-dac-trung-cua-mau-so-lieu", "T",
             "Tính số đặc trưng đo xu thế trung tâm (số trung bình, trung vị, tứ phân vị, mốt) và đo độ phân tán (khoảng biến thiên, khoảng tứ phân vị, phương sai, độ lệch chuẩn) của mẫu số liệu không ghép nhóm; số gần đúng và sai số.",
             "Số đặc trưng của mẫu số liệu không ghép nhóm", "Số đặc trưng của mẫu số liệu",
             "Phiếu bài tập Toán 10: số trung bình, trung vị, tứ phân vị, khoảng biến thiên, khoảng tứ phân vị, phương sai, độ lệch chuẩn. 100 câu có đáp án.",
             "Trung vị: giá trị chính giữa khi sắp xếp", "Phương sai: trung bình của bình phương độ lệch; độ lệch chuẩn là căn bậc hai.",
             ["Sắp xếp mẫu số liệu theo thứ tự không giảm trước khi tìm trung vị, tứ phân vị.",
              "Khoảng biến thiên R = giá trị lớn nhất − giá trị nhỏ nhất; khoảng tứ phân vị Δ_Q = Q₃ − Q₁.",
              "Phương sai s² = trung bình của (xᵢ − x̄)²; độ lệch chuẩn s = √s²."],
             [("3; 5; 7; 8; 12", ["Giá trị chính giữa."], "Trung vị 7."),
              ("2; 4; 6; 8", ["x̄ = 5; độ lệch ±1, ±3.", "s² = (9 + 1 + 1 + 9) : 4."], "s² = 5.")],
             [("Tìm trung vị mà chưa sắp xếp", "Phải sắp xếp trước."),
              ("Chia cho n − 1 khi tính phương sai mẫu trong SGK", "SGK lớp 10 chia cho n.")],
             [("Khi nào dùng trung vị thay cho số trung bình?", "Khi mẫu có giá trị bất thường (quá lớn hoặc quá nhỏ)."),
              ("Độ lệch chuẩn nhỏ nghĩa là gì?", "Các số liệu tập trung gần số trung bình.")],
             [S("Số trung bình, trung vị", (mkn(m_dac_trung, "dac_trung"), 20)),
              S("Tứ phân vị", (mkn(m_dac_trung, "dac_trung"), 20)),
              S("Khoảng biến thiên", (mkn(m_dac_trung, "dac_trung"), 20)),
              S("Phương sai", (mkn(m_dac_trung, "dac_trung"), 20)),
              S("Luyện tập chung", (mkn(m_dac_trung, "dac_trung"), 20))])


# ------------------------------------------------------------ 8–9. Hàm số bậc hai, dấu tam thức
def m_ham_bac_hai():
    a = ch([1, -1, 2, -2, 3])
    h, kk = ri(-4, 4), ri(-6, 6)
    b, c = -2 * a * h, a * h * h + kk
    f = "y = " + poly([a, b, c])
    k = ri(0, 3)
    if k == 0:
        return M("Tọa độ đỉnh của parabol %s là" % f, pt(h, kk), [pt(-h, kk) if h else pt(1, kk), pt(h, -kk) if kk else pt(h, 1), pt(kk, h) if kk != h else pt(h + 1, kk)],
                 "x = −b/(2a) = %s; y = %s." % (sn(h), sn(kk)))
    if k == 1:
        return M("Trục đối xứng của parabol %s là" % f, "x = %s" % sn(h), ["x = %s" % sn(x) for x in (-h, kk, Fr(-b, a)) if x != h] + ["y = %s" % sn(h)], "x = −b/(2a) = %s." % sn(h))
    if k == 2:
        good = ("(−∞; %s)" % sn(h)) if a < 0 else ("(%s; +∞)" % sn(h))
        bad = ("(%s; +∞)" % sn(h)) if a < 0 else ("(−∞; %s)" % sn(h))
        return M("Hàm số %s đồng biến trên khoảng nào?" % f, good, [bad, "(−∞; %s)" % sn(kk) if a > 0 else "(%s; +∞)" % sn(kk), "ℝ"],
                 "a %s 0 nên hàm số đồng biến trên %s." % ("&gt;" if a > 0 else "&lt;", good))
    return M("Hàm số %s có giá trị %s là" % (f, "nhỏ nhất" if a > 0 else "lớn nhất"), sn(kk), [sn(h), sn(-kk) if kk else sn(1), sn(c)] if c != kk else [sn(h), sn(-kk) if kk else sn(1), sn(kk + 1)],
             "Giá trị %s đạt tại đỉnh: y = %s." % ("nhỏ nhất" if a > 0 else "lớn nhất", sn(kk)))


def m_dau_tam_thuc():
    x1, x2 = sorted(R_sample(range(-8, 9), 2))
    a = ch([1, -1, 2])
    f = poly([a, -a * (x1 + x2), a * x1 * x2])
    rel = ch(["&gt;", "&lt;", "≥", "≤"])
    pos = (rel in ("&gt;", "≥")) == (a > 0)
    br = rel in ("≥", "≤")
    inside = iv(x1, x2, "[" if br else "(", "]" if br else ")")
    outside = "(−∞; %s%s ∪ %s%s; +∞)" % (sn(x1), "]" if br else ")", "[" if br else "(", sn(x2))
    out = lambda u, v, b2: "(−∞; %s%s ∪ %s%s; +∞)" % (sn(u), "]" if b2 else ")", "[" if b2 else "(", sn(v))
    ins = lambda u, v, b2: iv(u, v, "[" if b2 else "(", "]" if b2 else ")")
    fam = out if pos else ins
    good = outside if pos else inside
    bad = inside if pos else outside
    return M("Tập nghiệm của bất phương trình %s %s 0 là" % (f, rel), good, [bad, fam(-x2, -x1, br), fam(x1, x2, not br)],
             "Tam thức có hai nghiệm %s và %s, a %s 0: %s." % (sn(x1), sn(x2), "&gt;" if a > 0 else "&lt;", "ngoài khoảng hai nghiệm cùng dấu a" if pos == (a > 0) or True else ""))


def m_pt_can():
    x = ri(1, 9)
    c = ri(0, x - 1) if x > 1 else 0
    r = x - c
    a = ri(1, 5)
    b = r * r - a * x
    s2 = None
    # √(ax + b) = x − c
    # bình phương: ax + b = x² − 2cx + c²  ⇒ x² − (2c + a)x + c² − b = 0
    p, q = 2 * c + a, c * c - b
    d = p * p - 4 * q
    if d < 0:
        return None
    sd = math.isqrt(d)
    if sd * sd != d:
        return None
    roots = sorted({Fr(p + sd, 2), Fr(p - sd, 2)})
    ok = [t for t in roots if t >= c and a * t + b >= 0]
    if len(ok) != 1 or ok[0].denominator != 1:
        return None
    other = [t for t in roots if t not in ok]
    return M("Giải phương trình √(%s) = %s" % (poly([a, b]), poly([1, -c])), "x = %s" % sn(ok[0]),
             ["x = %s và x = %s" % (sn(roots[0]), sn(roots[1])) if len(roots) == 2 else "Vô nghiệm", "x = %s" % sn(other[0]) if other else "x = %s" % sn(ok[0] + 1), "Vô nghiệm"],
             "Điều kiện x ≥ %s. Bình phương hai vế: x² − %dx + %s = 0, chỉ nhận nghiệm x = %s." % (sn(c), p, sn(q), sn(ok[0])))


def u8():
    return U("ham-so-bac-hai-va-do-thi", "S",
             "Nhận biết hàm số, tập xác định, tập giá trị, tính đồng biến, nghịch biến; hàm số bậc hai, đồ thị parabol, tọa độ đỉnh, trục đối xứng; ứng dụng giải bài toán thực tế.",
             "Hàm số bậc hai và đồ thị", "Hàm số bậc hai",
             "Phiếu bài tập Toán 10: hàm số bậc hai y = ax² + bx + c, tọa độ đỉnh, trục đối xứng, khoảng đồng biến, nghịch biến, giá trị lớn nhất, nhỏ nhất. 100 câu có đáp án.",
             "Đỉnh I(−b/2a; −Δ/4a)", "a > 0: giá trị nhỏ nhất tại đỉnh; a < 0: giá trị lớn nhất tại đỉnh.",
             ["Tọa độ đỉnh: x = −b/(2a), thay vào để được y.",
              "Trục đối xứng là đường thẳng x = −b/(2a).",
              "a &gt; 0: nghịch biến trên (−∞; −b/2a), đồng biến trên (−b/2a; +∞); a &lt; 0 thì ngược lại."],
             [("y = x² − 4x + 3", ["x = 2, y = −1."], "Đỉnh (2; −1)."),
              ("y = −2x² + 8x", ["x = 2, y = 8."], "Giá trị lớn nhất 8.")],
             [("Quên dấu trừ trong −b/(2a)", "Với y = x² − 4x + 3: x = −(−4)/2 = 2."),
              ("a &gt; 0 mà nói có giá trị lớn nhất", "a &gt; 0 parabol quay lên, chỉ có giá trị nhỏ nhất.")],
             [("Cầu vồng, cổng parabol liên quan gì?", "Nhiều công trình kiến trúc có dạng parabol."),
              ("Bài toán tối ưu nào dùng hàm số bậc hai?", "Tìm giá bán để doanh thu lớn nhất, ném bóng cao nhất…")],
             [S("Tọa độ đỉnh", (mkn(m_ham_bac_hai, "ham_bh"), 20)),
              S("Trục đối xứng", (mkn(m_ham_bac_hai, "ham_bh"), 20)),
              S("Đồng biến, nghịch biến", (mkn(m_ham_bac_hai, "ham_bh"), 20)),
              S("Giá trị lớn nhất, nhỏ nhất", (mkn(m_ham_bac_hai, "ham_bh"), 20)),
              S("Luyện tập chung", (mkn(m_ham_bac_hai, "ham_bh"), 20))])


def u9():
    return U("dau-tam-thuc-bac-hai-bat-phuong-trinh-bac-hai", "S",
             "Giải thích định lí về dấu của tam thức bậc hai; giải bất phương trình bậc hai một ẩn; giải phương trình quy về phương trình bậc hai dạng √(ax² + bx + c) = √(dx² + ex + f), √(ax + b) = cx + d.",
             "Dấu của tam thức bậc hai. Bất phương trình bậc hai", "Dấu tam thức bậc hai",
             "Phiếu bài tập Toán 10: dấu của tam thức bậc hai, giải bất phương trình bậc hai, phương trình chứa căn quy về bậc hai. 100 câu có đáp án.",
             "Ngoài khoảng hai nghiệm: cùng dấu a", "Trong khoảng hai nghiệm: trái dấu a.",
             ["Tìm nghiệm của tam thức f(x) = ax² + bx + c.",
              "Lập bảng xét dấu: f(x) cùng dấu a ở ngoài khoảng hai nghiệm, trái dấu a ở trong khoảng hai nghiệm.",
              "Phương trình chứa căn: đặt điều kiện, bình phương hai vế, giải rồi thử lại."],
             [("x² − 5x + 6 &lt; 0", ["Nghiệm 2 và 3, a &gt; 0."], "(2; 3)."),
              ("√(x + 3) = x − 3", ["x ≥ 3; x + 3 = x² − 6x + 9.", "x² − 7x + 6 = 0 ⇒ x = 1 (loại), x = 6."], "x = 6.")],
             [("Lấy trong khoảng khi tam thức dương và a &gt; 0", "a &gt; 0 thì dương ở ngoài khoảng hai nghiệm."),
              ("Không thử lại nghiệm sau khi bình phương", "Bình phương có thể sinh nghiệm ngoại lai.")],
             [("Khi Δ < 0 thì sao?", "f(x) luôn cùng dấu với a với mọi x."),
              ("Vì sao phải thử lại?", "Vì bình phương hai vế không phải phép biến đổi tương đương.")],
             [S("Xét dấu tam thức", (mkn(m_dau_tam_thuc, "dau_tt"), 20)),
              S("Bất phương trình bậc hai", (mkn(m_dau_tam_thuc, "dau_tt"), 20)),
              S("Phương trình chứa căn", (mkn(m_pt_can, "pt_can"), 20)),
              S("Luyện tập", (mkn(m_dau_tam_thuc, "dau_tt"), 10), (mkn(m_pt_can, "pt_can"), 10)),
              S("Luyện tập chung", (mkn(m_dau_tam_thuc, "dau_tt"), 10), (mkn(m_pt_can, "pt_can"), 10))])


# ------------------------------------------------------------ 10–11. Tọa độ, đường thẳng, đường tròn, conic
def gline(a, b, c):
    return terms([(a, "x"), (b, "y"), (c, "")]) + " = 0"


def m_duong_thang():
    k = ri(0, 4)
    A, B = (ri(-6, 6), ri(-6, 6)), (ri(-6, 6), ri(-6, 6))
    if A == B:
        return None
    if k == 0:
        if (A[0] + B[0]) % 2 or (A[1] + B[1]) % 2:
            return None
        M_ = ((A[0] + B[0]) // 2, (A[1] + B[1]) // 2)
        return M("Cho A%s, B%s. Tọa độ trung điểm của AB là" % (pt(*A), pt(*B)), pt(*M_), [pt(A[0] + B[0], A[1] + B[1]), pt((B[0] - A[0]) // 2, (B[1] - A[1]) // 2) if (B[0] - A[0]) % 2 == 0 else pt(M_[0] + 1, M_[1]), pt(M_[1], M_[0]) if M_[0] != M_[1] else pt(M_[0], M_[1] + 1)],
                 "x = (x_A + x_B)/2, y = (y_A + y_B)/2.")
    if k == 1:
        a, b = B[1] - A[1], A[0] - B[0]
        g = math.gcd(a, b) or 1
        a, b = a // g, b // g
        if a < 0 or (a == 0 and b < 0):
            a, b = -a, -b
        c = -(a * A[0] + b * A[1])
        return M("Phương trình tổng quát của đường thẳng đi qua A%s và B%s là" % (pt(*A), pt(*B)), gline(a, b, c), [gline(b, a, c), gline(a, -b, c) if b else gline(a, b, c + 1), gline(a, b, -c) if c else gline(a, b, 1)],
                 "Vectơ chỉ phương %s = %s ⇒ vectơ pháp tuyến (%s; %s); thay A để tìm c." % (vec("AB"), pt(B[0] - A[0], B[1] - A[1]), sn(a), sn(b)))
    if k == 2:
        a, b, c = ri(-5, 5), ri(-5, 5), ri(-9, 9)
        if a == 0 or b == 0:
            return None
        return M("Một vectơ pháp tuyến của đường thẳng %s là" % gline(a, b, c), pt(a, b), [pt(b, a) if a != b else pt(a, -b), pt(-b, a), pt(a, c)], "Đường thẳng ax + by + c = 0 có vectơ pháp tuyến (a; b) = %s." % pt(a, b))
    if k == 3:
        a, b, d = ch(TRIPLES)
        a, b = a * ch([1, -1]), b * ch([1, -1])
        x0, y0 = ri(-4, 4), ri(-4, 4)
        dist = ri(1, 5)
        c = dist * d - a * x0 - b * y0
        return M("Khoảng cách từ điểm M%s đến đường thẳng %s là" % (pt(x0, y0), gline(a, b, c)), num(dist), [num(dist * d), show(Fr(dist * d, a * a + b * b)), num(dist + 1)],
                 "d = |%s| / √(%d + %d) = %d / %d = %d." % (sn(a * x0 + b * y0 + c), a * a, b * b, dist * d, d, dist))
    a, b = ri(-5, 5), ri(-5, 5)
    if a == 0 or b == 0:
        return None
    c1, c2 = ri(-9, 9), ri(-9, 9)
    rel = ch(["ss", "vg"])
    if rel == "ss":
        l2 = (a * 2, b * 2, c2 * 2 + 1)
        ans = "Song song"
    else:
        l2 = (-b, a, c2)
        ans = "Vuông góc"
    return M("Vị trí tương đối của hai đường thẳng %s và %s là" % (gline(a, b, c1), gline(*l2)), ans, [x for x in ("Song song", "Vuông góc", "Trùng nhau", "Cắt nhau nhưng không vuông góc") if x != ans],
             "So sánh hai vectơ pháp tuyến (%s; %s) và (%s; %s)." % (sn(a), sn(b), sn(l2[0]), sn(l2[1])))


def m_conic():
    k = ri(0, 3)
    if k == 0:
        a, b, R = ri(-6, 6), ri(-6, 6), ri(1, 9)
        sq_ = lambda v, t: (v + "²") if t == 0 else "(%s %s %d)²" % (v, "−" if t > 0 else "+", abs(t))
        eq = "%s + %s = %d" % (sq_("x", a), sq_("y", b), R * R)
        return M("Đường tròn %s có tâm và bán kính là" % eq, "I%s, R = %d" % (pt(a, b), R), ["I%s, R = %d" % (pt(-a, -b), R) if a or b else "I(1; 1), R = %d" % R, "I%s, R = %d" % (pt(a, b), R * R), "I%s, R = %d" % (pt(-a, -b), R * R) if a or b else "I(0; 0), R = %d" % (R * R)],
                 "Đường tròn (x − a)² + (y − b)² = R² có tâm I(a; b), bán kính R.")
    if k == 1:
        a, b = ri(-6, 6), ri(-6, 6)
        R = ri(1, 8)
        c = a * a + b * b - R * R
        rest = terms([(-2 * a, "x"), (-2 * b, "y"), (c, "")])
        eq = "x² + y²" + ("" if rest == "0" else (" − " + rest[1:] if rest.startswith("−") else " + " + rest))
        return M("Đường tròn %s = 0 có tâm và bán kính là" % eq, "I%s, R = %d" % (pt(a, b), R), ["I%s, R = %d" % (pt(-a, -b), R) if a or b else "I(1; 0), R = %d" % R, "I%s, R = %d" % (pt(2 * a, 2 * b), R) if a or b else "I(0; 1), R = %d" % R, "I%s, R = %d" % (pt(a, b), R * R)],
                 "x² + y² − 2ax − 2by + c = 0 có tâm I(a; b), R = √(a² + b² − c) = %d." % R)
    if k == 2:
        a, b, c = ch([(5, 3, 4), (5, 4, 3), (13, 5, 12), (13, 12, 5), (10, 6, 8), (10, 8, 6), (17, 8, 15), (25, 7, 24)])
        return M("Elip (E): x²/%d + y²/%d = 1 có tiêu cự bằng" % (a * a, b * b), num(2 * c), [num(c), num(2 * a), num(2 * b)], "c² = a² − b² = %d ⇒ c = %d, tiêu cự 2c = %d." % (c * c, c, 2 * c))
    p = ri(1, 12)
    return M("Parabol (P): y² = %dx có tiêu điểm là" % (2 * p), "F%s" % pt(Fr(p, 2), 0), ["F%s" % pt(p, 0), "F%s" % pt(2 * p, 0), "F%s" % pt(0, Fr(p, 2))],
             "y² = 2px có tiêu điểm F(p/2; 0) với p = %d." % p)


def u10():
    return U("toa-do-va-phuong-trinh-duong-thang", "H",
             "Nhận biết tọa độ của vectơ, điểm; trung điểm, trọng tâm; phương trình tổng quát, tham số của đường thẳng; vị trí tương đối, góc giữa hai đường thẳng; khoảng cách từ một điểm đến một đường thẳng.",
             "Tọa độ và phương trình đường thẳng", "Phương trình đường thẳng",
             "Phiếu bài tập Toán 10: tọa độ trung điểm, phương trình tổng quát của đường thẳng, vectơ pháp tuyến, vị trí tương đối, khoảng cách từ điểm đến đường thẳng. 100 câu có đáp án.",
             "ax + by + c = 0 có vectơ pháp tuyến (a; b)", "d(M, Δ) = |ax₀ + by₀ + c| / √(a² + b²).",
             ["Đường thẳng qua M(x₀; y₀) có vectơ pháp tuyến (a; b): a(x − x₀) + b(y − y₀) = 0.",
              "Vectơ chỉ phương (u₁; u₂) cho vectơ pháp tuyến (u₂; −u₁).",
              "Khoảng cách: d = |ax₀ + by₀ + c| / √(a² + b²)."],
             [("Qua A(1; 2), B(3; 6)", ["AB = (2; 4) ⇒ n = (2; −1).", "2(x − 1) − (y − 2) = 0."], "2x − y = 0."),
              ("M(1; 1) đến 3x + 4y − 2 = 0", ["|3 + 4 − 2| / 5."], "1.")],
             [("Dùng vectơ chỉ phương làm vectơ pháp tuyến", "Đổi chỗ hai tọa độ và đổi dấu một tọa độ."),
              ("Quên trị tuyệt đối khi tính khoảng cách", "Khoảng cách luôn không âm.")],
             [("Hai đường thẳng vuông góc khi nào?", "Khi tích vô hướng hai vectơ pháp tuyến bằng 0."),
              ("Phương trình tham số dùng khi nào?", "Khi biết một điểm và vectơ chỉ phương.")],
             [S("Tọa độ trung điểm", (mkn(m_duong_thang, "dthang"), 20)),
              S("Phương trình đường thẳng", (mkn(m_duong_thang, "dthang"), 20)),
              S("Vị trí tương đối", (mkn(m_duong_thang, "dthang"), 20)),
              S("Khoảng cách", (mkn(m_duong_thang, "dthang"), 20)),
              S("Luyện tập chung", (mkn(m_duong_thang, "dthang"), 20))])


def u11():
    return U("duong-tron-va-ba-duong-conic", "H",
             "Lập phương trình đường tròn khi biết tâm và bán kính; xác định tâm và bán kính từ phương trình; phương trình tiếp tuyến; nhận biết ba đường conic (elip, hypebol, parabol) và các yếu tố.",
             "Đường tròn và ba đường conic", "Đường tròn và conic",
             "Phiếu bài tập Toán 10: phương trình đường tròn, tâm và bán kính, elip, tiêu cự, parabol, tiêu điểm. 100 câu có đáp án.",
             "(x − a)² + (y − b)² = R²: tâm I(a; b)", "Elip: c² = a² − b²; parabol y² = 2px: tiêu điểm F(p/2; 0).",
             ["Đường tròn tâm I(a; b), bán kính R: (x − a)² + (y − b)² = R².",
              "x² + y² − 2ax − 2by + c = 0 là đường tròn khi a² + b² − c &gt; 0, bán kính √(a² + b² − c).",
              "Elip x²/a² + y²/b² = 1 (a &gt; b &gt; 0): c² = a² − b², tiêu cự 2c."],
             [("(x − 2)² + (y + 1)² = 9", ["Tâm (2; −1)."], "R = 3."),
              ("x²/25 + y²/9 = 1", ["c² = 25 − 9 = 16."], "Tiêu cự 8.")],
             [("Đọc tâm (x + 1)² là I(1; …)", "(x + 1)² = (x − (−1))² nên hoành độ tâm là −1."),
              ("Lấy R² làm bán kính", "Bán kính là căn bậc hai của vế phải.")],
             [("Quỹ đạo hành tinh có dạng gì?", "Gần đúng là elip với Mặt Trời ở một tiêu điểm."),
              ("Ăng-ten chảo dùng tính chất gì?", "Tính chất tiêu điểm của parabol: tia song song phản xạ về tiêu điểm.")],
             [S("Phương trình đường tròn", (mkn(m_conic, "conic"), 20)),
              S("Tâm và bán kính", (mkn(m_conic, "conic"), 20)),
              S("Elip", (mkn(m_conic, "conic"), 20)),
              S("Parabol", (mkn(m_conic, "conic"), 20)),
              S("Luyện tập chung", (mkn(m_conic, "conic"), 20))])


# ------------------------------------------------------------ 12–14. Tổ hợp, nhị thức Newton, xác suất
def m_to_hop():
    k = ri(0, 4)
    n = ri(4, 10)
    r = ri(2, min(4, n - 1))
    if k == 0:
        return M("Tính %s" % A_(n, r), num(math.perm(n, r)), [num(math.comb(n, r)), num(n ** r), num(math.factorial(n))], "%s = %d!/%d! = %s." % (A_(n, r), n, n - r, num(math.perm(n, r))))
    if k == 1:
        return M("Tính %s" % C_(n, r), num(math.comb(n, r)), [num(math.perm(n, r)), num(math.comb(n, r - 1)) if math.comb(n, r - 1) != math.comb(n, r) else num(math.comb(n, r) + 1), num(n * r)],
                 "%s = %d!/(%d! · %d!) = %s." % (C_(n, r), n, r, n - r, num(math.comb(n, r))))
    if k == 2:
        return M("Có bao nhiêu cách xếp %d bạn ngồi vào một hàng %d ghế?" % (n, n), num(math.factorial(n)), [num(n * n), num(2 ** n), num(math.factorial(n - 1))], "Số hoán vị của %d phần tử: %d! = %s." % (n, n, num(math.factorial(n))))
    if k == 3:
        return M("Từ một nhóm %d học sinh, có bao nhiêu cách chọn %d bạn đi dự đại hội?" % (n + 4, r), num(math.comb(n + 4, r)), [num(math.perm(n + 4, r)), num((n + 4) * r), num(math.comb(n + 4, r - 1))],
                 "Chọn không phân biệt thứ tự: %s = %s." % (C_(n + 4, r), num(math.comb(n + 4, r))))
    a, b = ri(2, 8), ri(2, 8)
    if ri(0, 1):
        return M("Một bạn có %d chiếc áo và %d chiếc quần. Có bao nhiêu cách chọn một bộ quần áo?" % (a, b), num(a * b), [num(a + b), num(a ** b), num(a * b + 1)], "Quy tắc nhân: %d · %d = %d." % (a, b, a * b))
    return M("Có %d cuốn sách Toán và %d cuốn sách Văn khác nhau. Có bao nhiêu cách chọn một cuốn sách?" % (a, b), num(a + b), [num(a * b), num(a + b - 1), num(2 * (a + b))], "Quy tắc cộng: %d + %d = %d." % (a, b, a + b))


def m_newton():
    n = ch([3, 4, 5])
    a, b = ri(1, 4), ri(-4, 4)
    if b == 0:
        return None
    k = ri(1, n - 1)
    coeff = math.comb(n, k) * a ** (n - k) * b ** k
    w = [math.comb(n, k) * a ** (n - k) * abs(b) ** k, math.comb(n, k), a ** (n - k) * b ** k]
    xp = "x" + (sup(n - k) if n - k > 1 else "")
    ax_ = ("%dx" % a) if a != 1 else "x"
    return M("Hệ số của %s trong khai triển (%s)%s là" % (xp, poly([a, b]), sup(n)), sn(coeff), [sn(x) for x in w if x != coeff] + [sn(coeff + math.comb(n, k))],
             "Số hạng chứa %s: %s · %s · %s, hệ số %s." % (xp, C_(n, k), pw(ax_, n - k) if a == 1 else "(%s)%s" % (ax_, sup(n - k) if n - k > 1 else ""), pw(b, k), sn(coeff)))


def m_xs10():
    k = ri(0, 4)
    if k == 4:
        nam, nu = ri(3, 9), ri(2, 8)
        r = ri(2, 3)
        tot = math.comb(nam + nu, r)
        bad = math.comb(nam, r)
        return M("Một nhóm có %d nam và %d nữ. Chọn ngẫu nhiên %d người. Xác suất để có ít nhất một nữ là" % (nam, nu, r), fq(1 - Fr(bad, tot)), [fq(Fr(bad, tot)), fq(Fr(nu, nam + nu)), fq(Fr(math.comb(nu, r), tot))],
                 "Biến cố đối «không có nữ»: %s = %d cách; P = 1 − %d/%d." % (C_(nam, r), bad, bad, tot))
    if k == 0:
        nam, nu = ri(3, 8), ri(3, 8)
        r = ri(2, 3)
        tot = math.comb(nam + nu, r)
        good = math.comb(nu, r)
        return M("Một nhóm có %d nam và %d nữ. Chọn ngẫu nhiên %d người. Xác suất để cả %d người đều là nữ là" % (nam, nu, r, r), fq(Fr(good, tot)), [fq(Fr(nu, nam + nu)), fq(Fr(math.comb(nam, r), tot)), fq(Fr(good, math.perm(nam + nu, r)))],
                 "n(Ω) = %s = %d; n(A) = %s = %d." % (C_(nam + nu, r), tot, C_(nu, r), good))
    if k == 1:
        s = ri(3, 11)
        c = sum(1 for x in range(1, 7) for y in range(1, 7) if x + y >= s)
        return M("Gieo một con xúc xắc cân đối hai lần. Xác suất để tổng số chấm không nhỏ hơn %d là" % s, fq(Fr(c, 36)), [fq(Fr(36 - c, 36)), fq(Fr(c, 12)), fq(Fr(c + 1, 36))],
                 "n(Ω) = 36; đếm được %d kết quả có tổng ≥ %d." % (c, s))
    if k == 2:
        n = ri(5, 9)
        return M("Xếp ngẫu nhiên %d bạn (trong đó có An và Bình) thành một hàng ngang. Xác suất để An và Bình đứng cạnh nhau là" % n, fq(Fr(2, n)), [fq(Fr(1, n)), fq(Fr(2, n - 1)), fq(Fr(1, math.comb(n, 2)))],
                 "Ghép An, Bình thành một khối: 2 · %d! cách trên %d! cách ⇒ 2/%d." % (n - 1, n, n))
    r, b = ri(2, 6), ri(2, 6)
    tot = math.comb(r + b, 2)
    good = r * b
    return M("Hộp có %d bi đỏ và %d bi xanh. Lấy ngẫu nhiên 2 viên. Xác suất lấy được 2 viên khác màu là" % (r, b), fq(Fr(good, tot)), [fq(Fr(math.comb(r, 2) + math.comb(b, 2), tot)), fq(Fr(good, (r + b) ** 2)), fq(Fr(1, 2)) if Fr(good, tot) != Fr(1, 2) else fq(Fr(1, 3))],
             "n(Ω) = %s = %d; chọn 1 đỏ và 1 xanh: %d · %d = %d." % (C_(r + b, 2), tot, r, b, good))


def u12():
    return U("quy-tac-dem-hoan-vi-chinh-hop-to-hop", "S",
             "Vận dụng quy tắc cộng, quy tắc nhân, sơ đồ hình cây; tính số hoán vị, chỉnh hợp, tổ hợp; giải các bài toán đếm thực tế.",
             "Quy tắc đếm. Hoán vị, chỉnh hợp, tổ hợp", "Đại số tổ hợp",
             "Phiếu bài tập Toán 10: quy tắc cộng, quy tắc nhân, hoán vị, chỉnh hợp, tổ hợp, bài toán đếm thực tế. 100 câu có đáp án.",
             "Có thứ tự: chỉnh hợp; không thứ tự: tổ hợp", "Pₙ = n!; Aₙᵏ = n!/(n − k)!; Cₙᵏ = n!/(k!(n − k)!).",
             ["Quy tắc cộng khi chọn một trong các phương án; quy tắc nhân khi thực hiện liên tiếp nhiều bước.",
              "Hoán vị: sắp xếp n phần tử; chỉnh hợp: chọn k phần tử có thứ tự; tổ hợp: chọn k phần tử không thứ tự.",
              "Aₙᵏ = Cₙᵏ · k!."],
             [("Chọn 3 bạn trong 10 bạn", ["Không thứ tự: C₁₀³."], "120 cách."),
              ("Chọn lớp trưởng, lớp phó trong 10 bạn", ["Có thứ tự: A₁₀²."], "90 cách.")],
             [("Dùng chỉnh hợp khi chọn nhóm không phân biệt vai trò", "Không phân biệt thứ tự thì dùng tổ hợp."),
              ("Cộng khi phải nhân", "Các bước liên tiếp thì nhân.")],
             [("0! bằng bao nhiêu?", "Quy ước 0! = 1."),
              ("Cₙᵏ = Cₙⁿ⁻ᵏ vì sao?", "Chọn k phần tử cũng là chọn n − k phần tử để bỏ lại.")],
             [S("Quy tắc cộng, quy tắc nhân", (mkn(m_to_hop, "to_hop"), 20)),
              S("Hoán vị", (mkn(m_to_hop, "to_hop"), 20)),
              S("Chỉnh hợp", (mkn(m_to_hop, "to_hop"), 20)),
              S("Tổ hợp", (mkn(m_to_hop, "to_hop"), 20)),
              S("Luyện tập chung", (mkn(m_to_hop, "to_hop"), 20))])


def u13():
    return U("nhi-thuc-newton", "S",
             "Khai triển nhị thức Newton (a + b)ⁿ với số mũ thấp (n = 4 hoặc n = 5) bằng tổ hợp; tìm hệ số của một số hạng.",
             "Nhị thức Newton", "Nhị thức Newton",
             "Phiếu bài tập Toán 10: khai triển nhị thức Newton (a + b)⁴, (a + b)⁵, hệ số của một số hạng, tam giác Pascal. 100 câu có đáp án.",
             "(a + b)ⁿ = Σ Cₙᵏ aⁿ⁻ᵏ bᵏ", "Hệ số của (a + b)⁴: 1, 4, 6, 4, 1; của (a + b)⁵: 1, 5, 10, 10, 5, 1.",
             ["Số hạng thứ k + 1: Cₙᵏ · aⁿ⁻ᵏ · bᵏ.",
              "Với (ax + b)ⁿ, hệ số của xⁿ⁻ᵏ là Cₙᵏ · aⁿ⁻ᵏ · bᵏ.",
              "Chú ý dấu khi b âm: bᵏ âm khi k lẻ."],
             [("(x + 2)⁴, hệ số x²", ["C₄² · 2² = 6 · 4."], "24."),
              ("(2x − 1)⁵, hệ số x⁴", ["C₅¹ · 2⁴ · (−1) = −80."], "−80.")],
             [("Quên lũy thừa của hệ số a", "Hệ số gồm cả aⁿ⁻ᵏ."),
              ("Bỏ dấu âm của b", "(−1)ᵏ đổi dấu khi k lẻ.")],
             [("Tam giác Pascal là gì?", "Bảng số mà mỗi số bằng tổng hai số phía trên, cho các hệ số Cₙᵏ."),
              ("Tổng các hệ số của (a + b)ⁿ là bao nhiêu?", "2ⁿ (thay a = b = 1).")],
             [S("Khai triển (a + b)⁴", (mkn(m_newton, "newton"), 20)),
              S("Khai triển (a + b)⁵", (mkn(m_newton, "newton"), 20)),
              S("Hệ số của một số hạng", (mkn(m_newton, "newton"), 20)),
              S("Luyện tập", (mkn(m_newton, "newton"), 20)),
              S("Luyện tập chung", (mkn(m_newton, "newton"), 20))])


def u14():
    return U("xac-suat-co-dien", "T",
             "Nhận biết phép thử ngẫu nhiên, không gian mẫu, biến cố; biến cố đối; định nghĩa cổ điển của xác suất; tính xác suất bằng phương pháp tổ hợp, sơ đồ hình cây.",
             "Tính xác suất theo định nghĩa cổ điển", "Xác suất cổ điển",
             "Phiếu bài tập Toán 10: không gian mẫu, biến cố, xác suất cổ điển, chọn người, gieo xúc xắc hai lần, xếp hàng, lấy bi. 100 câu có đáp án.",
             "P(A) = n(A) : n(Ω)", "Dùng tổ hợp để đếm n(Ω) và n(A); P(Ā) = 1 − P(A).",
             ["Xác định không gian mẫu Ω và đếm n(Ω).",
              "Đếm số kết quả thuận lợi n(A) (thường dùng tổ hợp).",
              "P(A) = n(A) : n(Ω); khi khó đếm A thì tính qua biến cố đối."],
             [("5 nam, 4 nữ; chọn 2 người, cả 2 nữ", ["C₉² = 36; C₄² = 6."], "6/36 = 1/6."),
              ("Gieo xúc xắc 2 lần, tổng ≥ 11", ["(5;6), (6;5), (6;6)."], "3/36 = 1/12.")],
             [("Đếm n(Ω) bằng chỉnh hợp còn n(A) bằng tổ hợp", "Phải đếm cùng một kiểu (cùng có hoặc cùng không thứ tự)."),
              ("Quên trường hợp (6; 5) khác (5; 6)", "Hai lần gieo là có thứ tự.")],
             [("Biến cố đối là gì?", "Ā xảy ra khi và chỉ khi A không xảy ra; P(Ā) = 1 − P(A)."),
              ("Khi nào dùng sơ đồ hình cây?", "Khi phép thử gồm nhiều bước nối tiếp.")],
             [S("Chọn người", (mkn(m_xs10, "xs10"), 20)),
              S("Gieo xúc xắc", (mkn(m_xs10, "xs10"), 20)),
              S("Xếp hàng", (mkn(m_xs10, "xs10"), 20)),
              S("Lấy bi", (mkn(m_xs10, "xs10"), 20)),
              S("Luyện tập chung", (mkn(m_xs10, "xs10"), 20))])


UNITS = [u1, u2, u3, u4, u5, u6, u7, u8, u9, u10, u11, u12, u13, u14]
