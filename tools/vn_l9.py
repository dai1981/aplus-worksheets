# -*- coding: utf-8 -*-
"""
Việt Nam / Toán / Lớp 9（SGK Toán 9 Kết nối tri thức với cuộc sống の順）。
Hệ phương trình bậc nhất hai ẩn, phương trình quy về bậc nhất, bất phương trình, căn bậc hai và căn bậc ba,
tỉ số lượng giác, đường tròn, hàm số y = ax², phương trình bậc hai và Viète, tần số, xác suất, góc nội tiếp,
hình trụ – hình nón – hình cầu。π を含む答えは「12π cm²」の形。
"""
import math
from fractions import Fraction as Fr
from vn_hs import (M, U, S, bank, mkn, ri, ch, name, two_names, num, cap, pic, sn, par, fq, dz, pw, sup, poly, terms,
                   lin, rt, surd, sqrt_s, R_sample, MINUS, dong, deg, plot)
from vn_l8 import TRIPLES, show
from vn_l7 import fx


def pi(k, unit=""):
    k = Fr(k)
    s = ("π" if k == 1 else fq(k) + "π") if k else "0"
    return s + (" " + unit if unit else "")


def sys2(a, b, c, d, e, f):
    return "<span class='sys'>%s = %s<br>%s = %s</span>" % (terms([(a, "x"), (b, "y")]), sn(c), terms([(d, "x"), (e, "y")]), sn(f))


# ------------------------------------------------------------ 1–2. Hệ phương trình
def m_he():
    x, y = ri(-6, 8), ri(-6, 8)
    a, b, d, e = ri(-5, 5), ri(-5, 5), ri(-5, 5), ri(-5, 5)
    if 0 in (a, b, d, e) or a * e - b * d == 0:
        return None
    c, f = a * x + b * y, d * x + e * y
    P = lambda u, v: "(x; y) = (%s; %s)" % (sn(u), sn(v))
    if ri(0, 3) == 0:
        return M("Cặp số nào là nghiệm của hệ phương trình %s" % sys2(a, b, c, d, e, f), "(%s; %s)" % (sn(x), sn(y)),
                 ["(%s; %s)" % (sn(y), sn(x)) if x != y else "(%s; %s)" % (sn(x + 1), sn(y)), "(%s; %s)" % (sn(-x), sn(y)) if x else "(1; %s)" % sn(y), "(%s; %s)" % (sn(x), sn(y + 1))],
                 "Thay vào cả hai phương trình: %s và %s đều đúng." % (sn(c), sn(f)))
    return M("Giải hệ phương trình %s" % sys2(a, b, c, d, e, f), P(x, y), [P(y, x) if x != y else P(x + 1, y - 1), P(-x, -y) if x or y else P(1, 1), P(x + 1, y) if ri(0, 1) else P(x, y - 1)],
             "Dùng phương pháp thế hoặc cộng đại số, được x = %s, y = %s." % (sn(x), sn(y)))


def m_he_bai():
    k = ri(0, 3)
    if k == 0:
        g, c_ = ri(5, 30), ri(5, 30)
        return M("Vừa gà vừa chó có %d con, tổng cộng %d chân. Hỏi có bao nhiêu con chó?" % (g + c_, 2 * g + 4 * c_), "%d con" % c_, ["%d con" % x for x in (g, c_ + 2, (g + c_) // 2)],
                 "Gọi số gà x, số chó y: x + y = %d, 2x + 4y = %d ⇒ y = %d." % (g + c_, 2 * g + 4 * c_, c_))
    if k == 1:
        p1, p2 = ri(5, 20) * 1000, ri(5, 20) * 1000
        n1, n2 = ri(2, 8), ri(2, 8)
        m1, m2 = ri(2, 8), ri(2, 8)
        if p1 == p2 or n1 * m2 == n2 * m1:
            return None
        return M("Mua %d quyển vở và %d cây bút hết %s đồng; mua %d quyển vở và %d cây bút hết %s đồng. Giá một quyển vở là" % (n1, n2, num(n1 * p1 + n2 * p2), m1, m2, num(m1 * p1 + m2 * p2)),
                 dong(p1), [dong(p2), dong(p1 + 1000), dong((p1 + p2) // 2) if (p1 + p2) % 2000 == 0 else dong(p1 - 1000)],
                 "Gọi giá vở x, giá bút y, lập hệ và giải được x = %s đồng." % num(p1))
    if k == 2:
        t, u = ri(1, 9), ri(0, 9)
        if t == u:
            return None
        n = 10 * t + u
        return M("Một số có hai chữ số, tổng các chữ số là %d. Nếu đổi chỗ hai chữ số thì được số mới %s số cũ %d đơn vị. Tìm số đó." % (t + u, "lớn hơn" if u > t else "nhỏ hơn", abs(9 * (u - t))),
                 num(n), [num(10 * u + t) if u else num(n + 9), num(n + 1), num(n - 10) if n > 20 else num(n + 10)],
                 "Gọi số là 10a + b: a + b = %d và (10b + a) − (10a + b) = %s ⇒ a = %d, b = %d." % (t + u, sn(9 * (u - t)), t, u)) if u else None
    v1, v2 = ri(30, 60), ri(30, 60)
    t = ch([1, 2, 3])
    if v1 == v2:
        return None
    return M("Hai ô tô đi ngược chiều từ hai địa điểm cách nhau %d km, khởi hành cùng lúc và gặp nhau sau %d giờ. Vận tốc xe thứ nhất hơn xe thứ hai %d km/h. Vận tốc xe thứ nhất là" % ((v1 + v2) * t, t, abs(v1 - v2)),
             "%d km/h" % max(v1, v2), ["%d km/h" % x for x in (min(v1, v2), (v1 + v2) // 2, max(v1, v2) + 5)], "x + y = %d, x − y = %d ⇒ x = %d." % (v1 + v2, abs(v1 - v2), max(v1, v2)))


def u1():
    return U("he-hai-phuong-trinh-bac-nhat-hai-an", "S",
             "Nhận biết phương trình bậc nhất hai ẩn, hệ hai phương trình bậc nhất hai ẩn và nghiệm; giải hệ bằng phương pháp thế, phương pháp cộng đại số; dùng máy tính cầm tay.",
             "Hệ hai phương trình bậc nhất hai ẩn", "Hệ phương trình bậc nhất",
             "Phiếu bài tập Toán 9: phương trình bậc nhất hai ẩn, hệ hai phương trình, giải bằng phương pháp thế, cộng đại số, kiểm tra nghiệm. 100 câu có đáp án.",
             "Thế một ẩn hoặc cộng để khử một ẩn", "Nghiệm của hệ là cặp số thỏa mãn cả hai phương trình.",
             ["Phương pháp thế: rút một ẩn từ một phương trình rồi thế vào phương trình kia.",
              "Phương pháp cộng: nhân hai phương trình với số thích hợp để hệ số của một ẩn đối nhau rồi cộng.",
              "Thay cặp số vào cả hai phương trình để kiểm tra."],
             [("x + y = 5 và x − y = 1", ["Cộng: 2x = 6 ⇒ x = 3.", "y = 2."], "(3; 2)."),
              ("2x + y = 7 và x − y = 2", ["Cộng: 3x = 9."], "(3; 1).")],
             [("Chỉ thử một phương trình", "Nghiệm phải đúng với cả hai phương trình."),
              ("Viết nghiệm (y; x)", "Viết theo thứ tự (x; y).")],
             [("Hệ có thể vô nghiệm không?", "Có, khi hai đường thẳng song song."),
              ("Có dùng máy tính được không?", "Được, máy tính cầm tay có chức năng giải hệ hai phương trình.")],
             [S("Nghiệm của hệ", (mkn(m_he, "he"), 20)),
              S("Phương pháp thế", (mkn(m_he, "he"), 20)),
              S("Phương pháp cộng đại số", (mkn(m_he, "he"), 20)),
              S("Luyện tập", (mkn(m_he, "he"), 20)),
              S("Luyện tập chung", (mkn(m_he, "he"), 20))])


def u2():
    return U("giai-bai-toan-bang-cach-lap-he-phuong-trinh", "S",
             "Giải quyết một số vấn đề thực tiễn gắn với hệ hai phương trình bậc nhất hai ẩn.",
             "Giải bài toán bằng cách lập hệ phương trình", "Lập hệ phương trình",
             "Phiếu bài tập Toán 9: giải bài toán bằng cách lập hệ phương trình: gà và chó, mua hàng, số có hai chữ số, chuyển động. 100 câu có đáp án.",
             "Chọn hai ẩn, lập hai phương trình", "Đối chiếu nghiệm với điều kiện của ẩn trước khi kết luận.",
             ["Chọn ẩn và đặt điều kiện cho ẩn.",
              "Biểu diễn các đại lượng theo ẩn, lập hai phương trình từ hai dữ kiện.",
              "Giải hệ, kiểm tra điều kiện và trả lời."],
             [("36 con, 100 chân (gà và chó).", ["x + y = 36; 2x + 4y = 100.", "y = 14."], "14 con chó."),
              ("Tổng hai số 50, hiệu 8.", ["x + y = 50; x − y = 8."], "29 và 21.")],
             [("Chỉ lập một phương trình cho hai ẩn", "Cần hai phương trình độc lập."),
              ("Quên đơn vị khi trả lời", "Ghi rõ «con», «đồng», «km/h»…")],
             [("Bài toán cổ «gà chó» có từ đâu?", "Là bài toán dân gian, có trong nhiều sách toán cổ ở châu Á."),
              ("Có thể giải bằng một ẩn không?", "Có, nhưng lập hệ hai ẩn thường dễ hiểu hơn.")],
             [S("Gà và chó", (mkn(m_he_bai, "he_bai"), 20)),
              S("Mua hàng", (mkn(m_he_bai, "he_bai"), 20)),
              S("Số có hai chữ số", (mkn(m_he_bai, "he_bai"), 20)),
              S("Chuyển động", (mkn(m_he_bai, "he_bai"), 20)),
              S("Luyện tập chung", (mkn(m_he_bai, "he_bai"), 10), (mkn(m_he, "he"), 10))])


# ------------------------------------------------------------ 3–4. Phương trình quy về bậc nhất, bất phương trình
def m_pt_tich():
    k = ri(0, 2)
    a, b = ri(-9, 9), ri(-9, 9)
    if a == b:
        return None
    if k == 0:
        S_ = "S = {%s; %s}" % (sn(min(a, b)), sn(max(a, b)))
        return M("Giải phương trình (%s)(%s) = 0" % (poly([1, -a]), poly([1, -b])), S_,
                 ["S = {%s; %s}" % (sn(min(-a, -b)), sn(max(-a, -b))), "S = {%s}" % sn(a), "S = {%s; %s}" % (sn(min(a, -b)), sn(max(a, -b))) if a != -b else "S = {0}"],
                 "Tích bằng 0 khi một nhân tử bằng 0: x = %s hoặc x = %s." % (sn(a), sn(b)))
    if k == 1:
        c = ri(2, 5)
        if a % c:
            a = c * ri(-4, 4)
        if a == 0:
            return None
        r = Fr(-a, c)
        S_ = "S = {0; %s}" % sn(r) if r > 0 else "S = {%s; 0}" % sn(r)
        return M("Giải phương trình %s = 0" % poly([c, a, 0]), S_, ["S = {%s}" % sn(r), "S = {0; %s}" % sn(-r) if -r > 0 else "S = {%s; 0}" % sn(-r), "S = {0}"],
                 "Đặt nhân tử chung: x(%s) = 0." % poly([c, a]))
    x = ri(-9, 9)
    m = ri(1, 9)
    if x == -m or x == m:
        return None
    # (x + p)/(x − m) = 2 ⇒ x + p = 2x − 2m ⇒ x = p + 2m
    p = x - 2 * m
    return M("Giải phương trình %s = 2" % fx(poly([1, p]), poly([1, -m])), "x = %s" % sn(x), ["x = %s" % sn(m), "x = %s" % sn(-x) if x else "x = 1", "x = %s" % sn(p)],
             "ĐKXĐ: x ≠ %s. Nhân hai vế với x − %d: %s = 2x − %d ⇒ x = %s (thỏa mãn)." % (sn(m), m, poly([1, p]), 2 * m, sn(x)))


def m_bpt():
    a, b = ri(-6, 6), ri(-15, 15)
    if a == 0:
        return None
    x0 = ri(-8, 8)
    c = a * x0 + b
    rel = ch(["&gt;", "&lt;", "≥", "≤"])
    flip = {"&gt;": "&lt;", "&lt;": "&gt;", "≥": "≤", "≤": "≥"}
    r = rel if a > 0 else flip[rel]
    return M("Giải bất phương trình %s %s %s" % (poly([a, b]), rel, sn(c)), "x %s %s" % (r, sn(x0)), ["x %s %s" % (flip[r], sn(x0)), "x %s %s" % (r, sn(-x0)) if x0 else "x %s 1" % r, "x %s %s" % (rel if a < 0 else flip[rel], sn(x0 + 1))],
             "%s %s %s%s ⇒ x %s %s." % (poly([a, 0]), rel, sn(c - b), " (chia cho số âm thì đổi chiều)" if a < 0 else "", r, sn(x0)))


def u3():
    return U("phuong-trinh-quy-ve-phuong-trinh-bac-nhat", "S",
             "Giải phương trình tích dạng (ax + b)(cx + d) = 0; giải phương trình chứa ẩn ở mẫu quy về phương trình bậc nhất.",
             "Phương trình quy về phương trình bậc nhất một ẩn", "Phương trình tích, chứa ẩn ở mẫu",
             "Phiếu bài tập Toán 9: phương trình tích, đặt nhân tử chung, phương trình chứa ẩn ở mẫu, điều kiện xác định. 100 câu có đáp án.",
             "A · B = 0 ⇔ A = 0 hoặc B = 0", "Phương trình chứa ẩn ở mẫu: tìm ĐKXĐ trước, đối chiếu nghiệm sau.",
             ["Phương trình tích: cho từng nhân tử bằng 0 rồi giải.",
              "Phương trình chứa ẩn ở mẫu: tìm điều kiện xác định, quy đồng và khử mẫu, giải phương trình nhận được.",
              "Đối chiếu nghiệm với điều kiện xác định rồi kết luận."],
             [("(x − 2)(x + 5) = 0", ["x − 2 = 0 hoặc x + 5 = 0."], "S = {−5; 2}."),
              ("2x² − 6x = 0", ["2x(x − 3) = 0."], "S = {0; 3}.")],
             [("Chia hai vế cho x khi giải x² = 3x", "Sẽ mất nghiệm x = 0; hãy đưa về x(x − 3) = 0."),
              ("Quên loại nghiệm làm mẫu bằng 0", "Luôn đối chiếu với điều kiện xác định.")],
             [("Vì sao không được chia cho biểu thức chứa ẩn?", "Biểu thức đó có thể bằng 0, làm mất nghiệm."),
              ("ĐKXĐ là gì?", "Điều kiện để mọi mẫu thức trong phương trình khác 0.")],
             [S("Phương trình tích", (mkn(m_pt_tich, "pt_tich"), 20)),
              S("Đặt nhân tử chung", (mkn(m_pt_tich, "pt_tich"), 20)),
              S("Phương trình chứa ẩn ở mẫu", (mkn(m_pt_tich, "pt_tich"), 20)),
              S("Luyện tập", (mkn(m_pt_tich, "pt_tich"), 20)),
              S("Luyện tập chung", (mkn(m_pt_tich, "pt_tich"), 20))])


BDT9 = [("Nếu a &gt; b thì a + c … b + c", "&gt;", ["&lt;", "=", "≤"], "Cộng cùng một số vào hai vế, chiều bất đẳng thức không đổi."),
        ("Nếu a &gt; b và c &gt; 0 thì ac … bc", "&gt;", ["&lt;", "=", "≤"], "Nhân với số dương: giữ chiều."),
        ("Nếu a &gt; b và c &lt; 0 thì ac … bc", "&lt;", ["&gt;", "=", "≥"], "Nhân với số âm: đổi chiều."),
        ("Nếu a &gt; b và b &gt; c thì a … c", "&gt;", ["&lt;", "=", "≤"], "Tính chất bắc cầu."),
        ("Nếu a &lt; b thì −2a … −2b", "&gt;", ["&lt;", "=", "≤"], "Nhân với −2 (số âm) thì đổi chiều.")]


def m_bpt_nghiem():
    """Số nào là nghiệm? / nghiệm nguyên lớn nhất, nhỏ nhất."""
    a, b = ri(-6, 6), ri(-15, 15)
    if a == 0:
        return None
    x0 = ri(-8, 8)
    c = a * x0 + b
    rel = ch(["&gt;", "&lt;", "≥", "≤"])
    flip = {"&gt;": "&lt;", "&lt;": "&gt;", "≥": "≤", "≤": "≥"}
    r = rel if a > 0 else flip[rel]
    ok = lambda x: {"&gt;": x > x0, "&lt;": x < x0, "≥": x >= x0, "≤": x <= x0}[r]
    bpt = "%s %s %s" % (poly([a, b]), rel, sn(c))
    k = ri(0, 2)
    if k == 0:
        good = [x for x in range(x0 - 6, x0 + 7) if ok(x)]
        bad = [x for x in range(x0 - 6, x0 + 7) if not ok(x)]
        if len(bad) < 3:
            return None
        g = ch(good)
        return M("Số nào sau đây là một nghiệm của bất phương trình %s?" % bpt, sn(g), [sn(x) for x in R_sample(bad, 3)],
                 "Giải được x %s %s; chỉ %s thỏa mãn." % (r, sn(x0), sn(g)))
    if r in ("&gt;", "≥"):
        ans = x0 + 1 if r == "&gt;" else x0
        return M("Tìm nghiệm nguyên nhỏ nhất của bất phương trình %s." % bpt, sn(ans), [sn(ans - 1), sn(ans + 1), sn(-ans) if ans else "1"],
                 "x %s %s nên nghiệm nguyên nhỏ nhất là %s." % (r, sn(x0), sn(ans)))
    ans = x0 - 1 if r == "&lt;" else x0
    return M("Tìm nghiệm nguyên lớn nhất của bất phương trình %s." % bpt, sn(ans), [sn(ans + 1), sn(ans - 1), sn(-ans) if ans else "−1"],
             "x %s %s nên nghiệm nguyên lớn nhất là %s." % (r, sn(x0), sn(ans)))


_BPT_LOI = [("Bạn {n} có {m} nghìn đồng, mua bút giá {p} nghìn đồng một chiếc và một quyển vở giá {b} nghìn đồng. Bạn {n} mua được nhiều nhất bao nhiêu chiếc bút?", "bút"),
            ("Một thang máy chở tối đa {m} kg. Một người nặng {b} kg đi cùng các thùng hàng, mỗi thùng nặng {p} kg. Có thể chở nhiều nhất bao nhiêu thùng hàng?", "thùng"),
            ("Bạn {n} có {m} nghìn đồng, đã tiêu {b} nghìn đồng. Mỗi vé xe buýt giá {p} nghìn đồng. Bạn {n} mua được nhiều nhất bao nhiêu vé?", "vé")]


def m_bpt_loi():
    t, _ = ch(_BPT_LOI)
    p, b = ri(3, 12), ri(5, 30)
    m = b + p * ri(3, 12) + ri(0, p - 1)
    if "thang máy" in t:
        p, b = ri(15, 40), ri(45, 80)
        m = ch([300, 350, 400, 450, 500])
    n_ = (m - b) // p
    q = t.format(n=name(), m=m, p=p, b=b)
    return M(q, sn(n_), [sn(n_ + 1), sn(n_ - 1), sn(m // p)],
             "Gọi số cần tìm là x: %d + %dx ≤ %d ⇒ x ≤ %s. Số tự nhiên lớn nhất là %d." % (b, p, m, fq(Fr(m - b, p)), n_))


def u4():
    return U("bat-phuong-trinh-bac-nhat-mot-an", "S",
             "Nhận biết bất đẳng thức và tính chất (liên hệ với phép cộng, phép nhân, tính chất bắc cầu); bất phương trình bậc nhất một ẩn và cách giải.",
             "Bất đẳng thức. Bất phương trình bậc nhất một ẩn", "Bất phương trình bậc nhất",
             "Phiếu bài tập Toán 9: bất đẳng thức và tính chất, giải bất phương trình bậc nhất một ẩn, đổi chiều khi nhân với số âm. 100 câu có đáp án.",
             "Nhân, chia với số âm thì đổi chiều", "Cộng, trừ hai vế với cùng một số thì giữ chiều.",
             ["Chuyển vế các hạng tử, nhớ đổi dấu.",
              "Chia hai vế cho hệ số của x: hệ số dương giữ chiều, hệ số âm đổi chiều.",
              "Viết tập nghiệm: x &gt; a, x ≤ b, …"],
             [("2x − 3 &gt; 5", ["2x &gt; 8."], "x &gt; 4."),
              ("−3x + 1 ≤ 7", ["−3x ≤ 6.", "Chia cho −3, đổi chiều."], "x ≥ −2.")],
             [("Chia cho số âm mà không đổi chiều", "−3x ≤ 6 ⇒ x ≥ −2."),
              ("Nhầm &gt; với ≥", "Dấu «≥» có lấy cả giá trị bằng.")],
             [("Bất phương trình có thể vô số nghiệm không?", "Có, tập nghiệm thường là một khoảng."),
              ("Biểu diễn nghiệm trên trục số thế nào?", "Gạch bỏ phần không là nghiệm, dùng ngoặc tròn hoặc vuông ở đầu mút.")],
             [S("Tính chất bất đẳng thức", (mkn(bank(BDT9), "bdt9"), 5), (mkn(m_bpt, "bpt"), 15)),
              S("Giải bất phương trình", (mkn(m_bpt, "bpt"), 14), (mkn(m_bpt_nghiem, "bpt_nghiem"), 6)),
              S("Hệ số âm", (mkn(m_bpt, "bpt"), 14), (mkn(m_bpt_nghiem, "bpt_nghiem"), 6)),
              S("Nghiệm nguyên", (mkn(m_bpt_nghiem, "bpt_nghiem"), 14), (mkn(m_bpt, "bpt"), 6)),
              S("Giải toán bằng bất phương trình", (mkn(m_bpt_loi, "bpt_loi"), 12), (mkn(m_bpt, "bpt"), 4), (mkn(m_bpt_nghiem, "bpt_nghiem"), 4))])


# ------------------------------------------------------------ 5–6. Căn bậc hai, căn bậc ba
def m_can9():
    k = ri(0, 3)
    if k == 0:
        a = ri(-6, 6)
        if a == 0:
            return None
        return M("Tính ∛%s" % par(a ** 3), sn(a), [sn(-a), sn(a * a), "Không tồn tại" if a < 0 else sn(a + 1)], "Vì (%s)³ = %s nên ∛%s = %s." % (sn(a), sn(a ** 3), par(a ** 3), sn(a)))
    if k == 1:
        a, b = ri(1, 6), ri(-15, 15)
        if b % a:
            return None
        r = Fr(-b, a)
        return M("Điều kiện xác định của √(%s) là" % poly([a, b]), "x ≥ %s" % sn(r), ["x ≤ %s" % sn(r), "x &gt; %s" % sn(r), "x ≥ %s" % sn(-r) if r else "x ≥ 1"],
                 "Biểu thức dưới căn không âm: %s ≥ 0 ⇒ x ≥ %s." % (poly([a, b]), sn(r)))
    if k == 2:
        a = ri(1, 12)
        x = ri(-9, 9)
        if x == 0 or x == a:
            return None
        v = abs(x - a)
        return M("Với x = %s, tính √((x − %d)²)" % (sn(x), a), sn(v), [sn(x - a) if x - a != v else sn(-v), sn(x + a) if x + a != v else sn(v + 1), sn(v * v)], "√(A²) = |A| = |%s − %d| = %s." % (sn(x), a, sn(v)))
    a = ri(2, 20)
    return M("Căn bậc hai của %d là" % (a * a), "%d và %s" % (a, sn(-a)), ["%d" % a, "%s" % sn(-a), "%d và %s" % (a * a, sn(-a * a))], "Số dương có hai căn bậc hai đối nhau: ±%d; căn bậc hai số học là %d." % (a, a))


def m_bien_doi():
    k = ri(0, 3)
    if k == 0:
        a, b = ri(2, 9), ch([2, 3, 5, 6, 7])
        return M("Đưa thừa số ra ngoài dấu căn: √%d" % (a * a * b), surd(a, b), [surd(b, a) if rt(a)[1] == a else surd(a * a, b), surd(a, b * 2), surd(a + 1, b)], "√%d = √(%d² · %d) = %s." % (a * a * b, a, b, surd(a, b)))
    if k == 1:
        b = ch([2, 3, 5, 6, 7])
        p, q = ri(1, 6), ri(1, 6)
        r = ri(-5, 5)
        if r == 0 or p == q:
            return None
        n1, n2 = p * p * b, q * q * b
        tot = p + q * r
        return M("Rút gọn: √%d %s %d√%d" % (n1, "+" if r > 0 else "−", abs(r), n2), surd(tot, b) if tot else "0", [surd(p + q, b), surd(p + abs(r) * q, b) if r < 0 else surd(p - q * r, b), "√%d" % (n1 + n2)],
                 "√%d = %s, √%d = %s ⇒ kết quả %s." % (n1, surd(p, b), n2, surd(q, b), surd(tot, b) if tot else "0"))
    if k == 2:
        a, b = ri(1, 9), ch([2, 3, 5, 6, 7, 10])
        return M("Trục căn thức ở mẫu: %s" % fx(str(a), "√%d" % b), fx(surd(a, b) if a != 1 else "√%d" % b, str(b)) if math.gcd(a, b) == 1 else surd(Fr(a, b), b) if Fr(a, b).denominator == 1 else fx("%s√%d" % (sn(Fr(a, b).numerator) if Fr(a, b).numerator != 1 else "", b), str(Fr(a, b).denominator)),
                 [fx(str(a), str(b)), fx("√%d" % b, str(a)), fx(surd(a, b), str(b * b))], "Nhân cả tử và mẫu với √%d." % b)
    p, q = ch([2, 3, 5, 6, 7, 10, 11]), ri(2, 9)
    return M("Tính: √%d · √%d" % (p, p * q * q), num(p * q), ["√%d" % (p * p * q * q), num(p * q * q), num(q)], "√%d · √%d = √%d = %d." % (p, p * q * q, p * p * q * q, p * q))


def u5():
    return U("can-bac-hai-va-can-bac-ba", "S",
             "Nhận biết căn bậc hai, căn bậc hai số học, căn bậc ba của một số thực; căn thức bậc hai và điều kiện xác định; hằng đẳng thức √(A²) = |A|; tính giá trị bằng máy tính cầm tay.",
             "Căn bậc hai và căn bậc ba", "Căn bậc hai, căn bậc ba",
             "Phiếu bài tập Toán 9: căn bậc hai, căn bậc hai số học, căn bậc ba, điều kiện xác định của căn thức, √(A²) = |A|. 100 câu có đáp án.",
             "√(A²) = |A|", "Căn thức √A xác định khi A ≥ 0; căn bậc ba xác định với mọi số.",
             ["Số dương a có hai căn bậc hai là √a và −√a; căn bậc hai số học là √a.",
              "√A xác định khi A ≥ 0; √(A²) = |A|.",
              "∛a là số x sao cho x³ = a; số âm cũng có căn bậc ba (là số âm)."],
             [("√((x − 3)²) với x = 1", ["|1 − 3| = 2."], "2."),
              ("∛(−27)", ["(−3)³ = −27."], "−3.")],
             [("√((x − 3)²) = x − 3", "Phải lấy giá trị tuyệt đối: |x − 3|."),
              ("Cho ∛(−8) không tồn tại", "∛(−8) = −2.")],
             [("Căn bậc hai của số âm có không?", "Không có trong tập số thực."),
              ("Máy tính cầm tay tính căn thế nào?", "Dùng phím √ cho căn bậc hai, phím ∛ (hoặc x^(1/3)) cho căn bậc ba.")],
             [S("Căn bậc hai", (mkn(m_can9, "can9"), 20)),
              S("Điều kiện xác định", (mkn(m_can9, "can9"), 20)),
              S("√(A²) = |A|", (mkn(m_can9, "can9"), 20)),
              S("Căn bậc ba", (mkn(m_can9, "can9"), 20)),
              S("Luyện tập chung", (mkn(m_can9, "can9"), 20))])


def u6():
    return U("bien-doi-don-gian-bieu-thuc-chua-can", "S",
             "Thực hiện một số phép biến đổi đơn giản về căn thức bậc hai: căn của tích, thương; đưa thừa số ra ngoài và vào trong dấu căn; trục căn thức ở mẫu; rút gọn biểu thức.",
             "Biến đổi đơn giản biểu thức chứa căn", "Biến đổi biểu thức chứa căn",
             "Phiếu bài tập Toán 9: đưa thừa số ra ngoài dấu căn, rút gọn căn đồng dạng, trục căn thức ở mẫu, nhân chia căn thức. 100 câu có đáp án.",
             "√(A²B) = |A|√B", "Trục căn thức: nhân cả tử và mẫu với √B.",
             ["√(AB) = √A · √B và √(A/B) = √A : √B (A ≥ 0, B &gt; 0).",
              "Đưa thừa số ra ngoài: √(a²b) = a√b (a ≥ 0).",
              "Trục căn thức ở mẫu: a/√b = a√b/b."],
             [("√50", ["√(25 · 2) = 5√2."], "5√2."),
              ("√12 + √27", ["2√3 + 3√3."], "5√3.")],
             [("√12 + √27 = √39", "Không cộng các số dưới căn; đưa về căn đồng dạng."),
              ("6/√3 = 6√3", "Nhân cả tử và mẫu với √3: 6√3/3 = 2√3.")],
             [("Căn đồng dạng là gì?", "Các căn có cùng biểu thức dưới dấu căn sau khi rút gọn, như 2√3 và 5√3."),
              ("Vì sao phải trục căn thức?", "Để mẫu là số hữu tỉ, dễ tính và so sánh.")],
             [S("Đưa thừa số ra ngoài dấu căn", (mkn(m_bien_doi, "bien_doi"), 20)),
              S("Rút gọn căn đồng dạng", (mkn(m_bien_doi, "bien_doi"), 20)),
              S("Trục căn thức ở mẫu", (mkn(m_bien_doi, "bien_doi"), 20)),
              S("Luyện tập", (mkn(m_bien_doi, "bien_doi"), 20)),
              S("Luyện tập chung", (mkn(m_bien_doi, "bien_doi"), 20))])


# ------------------------------------------------------------ 7–8. Tỉ số lượng giác
SPECIAL = {30: ("1/2", "√3/2", "√3/3", "√3"), 45: ("√2/2", "√2/2", "1", "1"), 60: ("√3/2", "1/2", "√3", "√3/3")}


def trig_html(s):
    if "/" in s:
        a, b = s.split("/")
        return fx(a, b)
    return s


def m_ti_so_lg():
    k = ri(0, 2)
    if k == 0:
        a, b, c = ch(TRIPLES)
        fn = ch(["sin", "cos", "tan", "cot"])
        v = {"sin": Fr(a, c), "cos": Fr(b, c), "tan": Fr(a, b), "cot": Fr(b, a)}[fn]
        return M("Tam giác ABC vuông tại C có BC = %d, AC = %d, AB = %d. Tính %s A." % (a, b, c, fn), fq(v), [fq(x) for x in {Fr(a, c), Fr(b, c), Fr(a, b), Fr(b, a)} - {v}],
                 "sin = đối/huyền, cos = kề/huyền, tan = đối/kề, cot = kề/đối. Cạnh đối của góc A là BC = %d, cạnh kề là AC = %d." % (a, b))
    if k == 1:
        g = ch([30, 45, 60])
        i = ri(0, 3)
        fn = ["sin", "cos", "tan", "cot"][i]
        v = SPECIAL[g][i]
        allv = sorted({x for t in SPECIAL.values() for x in t} - {v})
        return M("Giá trị của %s %d° là" % (fn, g), trig_html(v), [trig_html(x) for x in R_sample(allv, len(allv))], "Bảng tỉ số lượng giác của các góc đặc biệt: %s %d° = %s." % (fn, g, trig_html(v)))
    a = ri(10, 80)
    k2 = ri(0, 1)
    if k2 == 0:
        return M("Cho sin α = sin %d°, góc α nhọn. Khi đó cos(90° − α) bằng" % a, "sin %d°" % a, ["cos %d°" % a, "tan %d°" % a, "sin %d°" % (90 - a)],
                 "Hai góc phụ nhau: sin góc này bằng cos góc kia: cos(90° − α) = sin α.")
    return M("Viết cos %d° thành tỉ số lượng giác của góc phụ với nó." % a, "sin %d°" % (90 - a), ["sin %d°" % a, "cos %d°" % (90 - a), "tan %d°" % (90 - a)], "cos α = sin(90° − α).")


def m_he_thuc():
    k = ri(0, 3)
    g = ch([30, 45, 60])
    if k == 0:
        c = ri(2, 12) * 2
        if g == 30:
            ans = num(c // 2)
            w = [surd(c // 2, 3), surd(c // 2, 2), num(c)]
        elif g == 60:
            ans = surd(c // 2, 3)
            w = [num(c // 2), surd(c // 2, 2), num(c)]
        else:
            ans = surd(c // 2, 2)
            w = [num(c // 2), surd(c // 2, 3), num(c)]
        return M("Tam giác ABC vuông tại A, cạnh huyền BC = %d cm, góc C = %d°. Tính AB." % (c, g), ans + " cm", [x + " cm" for x in w],
                 "AB = BC · sin C = %d · sin %d° = %s cm." % (c, g, ans))
    if k == 1:
        b = ri(2, 15)
        tv = {30: "√3/3", 45: "1", 60: "√3"}[g]
        ans = {30: fx(surd(b, 3), "3") if b % 3 else surd(b // 3, 3), 45: num(b), 60: surd(b, 3)}[g]
        return M("Tam giác ABC vuông tại A có AC = %d cm, góc C = %d°. Tính AB." % (b, g), ans + " cm",
                 [x + " cm" for x in (surd(b, 3) if g != 60 else (fx(surd(b, 3), "3") if b % 3 else surd(b // 3, 3)), num(b) if g != 45 else surd(b, 2), num(2 * b))],
                 "AB = AC · tan C = %d · tan %d° = %s cm." % (b, g, ans))
    if k == 2:
        h = ri(5, 40)
        g2 = ch([30, 45, 60])
        ans = {30: fx(surd(h, 3), "3") if h % 3 else surd(h // 3, 3), 45: num(h), 60: surd(h, 3)}[g2]
        return M("Một cột cờ có bóng dài %d m trên mặt đất, tia nắng tạo với mặt đất góc %d°. Chiều cao cột cờ là" % (h, g2), ans + " m",
                 [x + " m" for x in (num(2 * h), surd(h, 2), num(h) if g2 != 45 else surd(h, 3))],
                 "Chiều cao = bóng · tan %d° = %d · tan %d° = %s m." % (g2, h, g2, ans))
    a, b, c = ch(TRIPLES)
    return M("Tam giác ABC vuông tại A có AB = %d cm, BC = %d cm. Tính cos B." % (a, c), fq(Fr(a, c)), [fq(Fr(b, c)), fq(Fr(c, a)), fq(Fr(a, b))], "cos B = cạnh kề / cạnh huyền = AB/BC = %s." % fq(Fr(a, c)))


def u7():
    return U("ti-so-luong-giac-cua-goc-nhon", "H",
             "Nhận biết các tỉ số lượng giác sin, cos, tan, cot của góc nhọn; tỉ số lượng giác của các góc đặc biệt 30°, 45°, 60°; quan hệ giữa tỉ số lượng giác của hai góc phụ nhau.",
             "Tỉ số lượng giác của góc nhọn", "Tỉ số lượng giác",
             "Phiếu bài tập Toán 9: sin, cos, tan, cot của góc nhọn, giá trị lượng giác của góc 30°, 45°, 60°, hai góc phụ nhau. 100 câu có đáp án.",
             "sin = đối/huyền; cos = kề/huyền", "tan = đối/kề; cot = kề/đối. Góc phụ nhau: sin góc này = cos góc kia.",
             ["Với góc nhọn α trong tam giác vuông: sin α = đối/huyền, cos α = kề/huyền, tan α = đối/kề, cot α = kề/đối.",
              "Nhớ bảng: sin 30° = 1/2, sin 45° = √2/2, sin 60° = √3/2.",
              "Nếu α + β = 90° thì sin α = cos β, tan α = cot β."],
             [("Cạnh đối 3, kề 4, huyền 5.", ["sin = 3/5, cos = 4/5."], "tan = 3/4."),
              ("cos 60°", ["Bảng góc đặc biệt."], "1/2.")],
             [("Nhầm cạnh đối và cạnh kề", "Cạnh đối nằm đối diện với góc đang xét."),
              ("sin 30° = √3/2", "sin 30° = 1/2; cos 30° = √3/2.")],
             [("Vì sao sin và cos luôn nhỏ hơn 1?", "Vì cạnh góc vuông luôn ngắn hơn cạnh huyền."),
              ("Mẹo nhớ?", "«Sin đi học, cos không hư, tan đoàn kết, cot kết đoàn»: sin = đối/huyền, cos = kề/huyền…")],
             [S("Định nghĩa", (mkn(m_ti_so_lg, "ti_so_lg"), 20)),
              S("Góc đặc biệt", (mkn(m_ti_so_lg, "ti_so_lg"), 20)),
              S("Hai góc phụ nhau", (mkn(m_ti_so_lg, "ti_so_lg"), 20)),
              S("Luyện tập", (mkn(m_ti_so_lg, "ti_so_lg"), 20)),
              S("Luyện tập chung", (mkn(m_ti_so_lg, "ti_so_lg"), 20))])


def u8():
    return U("he-thuc-giua-canh-va-goc-cua-tam-giac-vuong", "H",
             "Giải thích hệ thức giữa cạnh và góc trong tam giác vuông; giải tam giác vuông; giải quyết bài toán thực tế (đo chiều cao, khoảng cách).",
             "Hệ thức giữa cạnh và góc của tam giác vuông", "Hệ thức cạnh và góc",
             "Phiếu bài tập Toán 9: hệ thức giữa cạnh và góc trong tam giác vuông, giải tam giác vuông, đo chiều cao cột cờ, ứng dụng thực tế. 100 câu có đáp án.",
             "Cạnh góc vuông = cạnh huyền · sin góc đối", "Cạnh góc vuông = cạnh góc vuông kia · tan góc đối.",
             ["b = a · sin B = a · cos C; c = a · sin C = a · cos B.",
              "b = c · tan B = c · cot C.",
              "Đo chiều cao: chiều cao = khoảng cách · tan góc nâng."],
             [("BC = 10, góc C = 30°.", ["AB = 10 · sin 30° = 5."], "5 cm."),
              ("Bóng 12 m, góc 60°.", ["12 · tan 60° = 12√3."], "12√3 m.")],
             [("Dùng sin của góc kề thay vì góc đối", "Cạnh góc vuông = huyền · sin góc đối diện."),
              ("Nhầm tan và cot", "tan = đối/kề.")],
             [("Giải tam giác vuông là gì?", "Tìm tất cả các cạnh và góc còn lại khi biết hai yếu tố (ít nhất một cạnh)."),
              ("Người xưa đo chiều cao kim tự tháp thế nào?", "Dùng bóng nắng và tỉ số giữa chiều cao và bóng.")],
             [S("Cạnh và góc", (mkn(m_he_thuc, "he_thuc"), 20)),
              S("Giải tam giác vuông", (mkn(m_he_thuc, "he_thuc"), 20)),
              S("Đo chiều cao", (mkn(m_he_thuc, "he_thuc"), 20)),
              S("Luyện tập", (mkn(m_he_thuc, "he_thuc"), 20)),
              S("Luyện tập chung", (mkn(m_he_thuc, "he_thuc"), 10), (mkn(m_ti_so_lg, "ti_so_lg"), 10))])


# ------------------------------------------------------------ 9–10. Đường tròn
def m_vi_tri():
    k = ri(0, 2)
    R = ri(3, 15)
    if k == 0:
        d = ch([R - ri(1, R - 1), R, R + ri(1, 8)])
        rel = "Cắt nhau tại hai điểm" if d < R else "Tiếp xúc nhau" if d == R else "Không giao nhau"
        return M("Đường tròn (O; %d cm) và đường thẳng a cách O một khoảng %d cm. Vị trí tương đối của a và (O) là" % (R, d), rel,
                 [x for x in ("Cắt nhau tại hai điểm", "Tiếp xúc nhau", "Không giao nhau", "Trùng nhau") if x != rel], "So sánh d = %d với R = %d." % (d, R))
    if k == 1:
        r = ri(2, R)
        d = ch([R + r, R - r, ri(R - r + 1, R + r - 1) if R + r - 1 > R - r + 1 else R + r + 2, R + r + ri(1, 5)])
        if d < 0 or (R == r and d == 0):
            return None
        rel = "Tiếp xúc ngoài" if d == R + r else "Tiếp xúc trong" if d == R - r and d > 0 else "Cắt nhau" if R - r < d < R + r else "Ở ngoài nhau" if d > R + r else "Đựng nhau"
        return M("Hai đường tròn (O; %d cm) và (O'; %d cm) có OO' = %d cm. Vị trí tương đối của hai đường tròn là" % (R, r, d), rel,
                 [x for x in ("Tiếp xúc ngoài", "Tiếp xúc trong", "Cắt nhau", "Ở ngoài nhau") if x != rel], "So sánh OO' = %d với R + r = %d và R − r = %d." % (d, R + r, R - r))
    a, b, c = ch(TRIPLES)
    return M("Từ điểm A ngoài đường tròn (O; %d cm) kẻ tiếp tuyến AB (B là tiếp điểm), OA = %d cm. Độ dài AB là" % (a, c), "%d cm" % b, ["%d cm" % x for x in (c - a, c + a, b + 1)],
             "Tiếp tuyến vuông góc với bán kính tại tiếp điểm: AB = √(%d² − %d²) = %d cm." % (c, a, b))


def m_cung():
    R = ri(2, 12)
    n = ch([30, 45, 60, 72, 90, 120, 135, 150, 180, 240, 270])
    if ri(0, 1):
        l = Fr(R * n, 180)
        return M("Tính độ dài cung %d° của đường tròn bán kính %d cm." % (n, R), pi(l, "cm"), [pi(x, "cm") for x in (Fr(R * R * n, 360), Fr(R * n, 360), l * 2)],
                 "l = πRn/180 = π · %d · %d/180 = %s." % (R, n, pi(l, "cm")))
    S_ = Fr(R * R * n, 360)
    return M("Tính diện tích hình quạt tròn bán kính %d cm, góc ở tâm %d°." % (R, n), pi(S_, "cm²"), [pi(x, "cm²") for x in (Fr(R * n, 180), S_ * 2, Fr(R * R * n, 180) if Fr(R * R * n, 180) != S_ * 2 else S_ + 1)],
             "S = πR²n/360 = π · %d · %d/360 = %s." % (R * R, n, pi(S_, "cm²")))


def u9():
    return U("duong-tron-vi-tri-tuong-doi-tiep-tuyen", "H",
             "Nhận biết tâm đối xứng, trục đối xứng của đường tròn; vị trí tương đối của đường thẳng và đường tròn, của hai đường tròn; tiếp tuyến của đường tròn và tính chất.",
             "Đường tròn. Vị trí tương đối. Tiếp tuyến", "Đường tròn và tiếp tuyến",
             "Phiếu bài tập Toán 9: vị trí tương đối của đường thẳng và đường tròn, của hai đường tròn, tiếp tuyến, tính độ dài tiếp tuyến. 100 câu có đáp án.",
             "d < R: cắt; d = R: tiếp xúc; d > R: không giao", "Tiếp tuyến vuông góc với bán kính tại tiếp điểm.",
             ["So sánh khoảng cách d từ tâm đến đường thẳng với bán kính R.",
              "Hai đường tròn: so sánh OO' với R + r và R − r.",
              "Tiếp tuyến vuông góc với bán kính tại tiếp điểm; hai tiếp tuyến cắt nhau tại một điểm thì hai đoạn tiếp tuyến bằng nhau."],
             [("R = 5, d = 3.", ["3 &lt; 5."], "Cắt nhau tại hai điểm."),
              ("R = 6, OA = 10.", ["AB = √(100 − 36)."], "8 cm.")],
             [("Cho tiếp xúc khi d &lt; R", "Tiếp xúc khi d = R."),
              ("Tính tiếp tuyến bằng OA − R", "Phải dùng Pythagore: √(OA² − R²).")],
             [("Đường tròn có bao nhiêu trục đối xứng?", "Vô số, mọi đường kính đều là trục đối xứng."),
              ("Bánh xe lăn trên đường minh họa điều gì?", "Mặt đường là tiếp tuyến của bánh xe.")],
             [S("Đường thẳng và đường tròn", (mkn(m_vi_tri, "vi_tri"), 20)),
              S("Hai đường tròn", (mkn(m_vi_tri, "vi_tri"), 20)),
              S("Tiếp tuyến", (mkn(m_vi_tri, "vi_tri"), 20)),
              S("Luyện tập", (mkn(m_vi_tri, "vi_tri"), 20)),
              S("Luyện tập chung", (mkn(m_vi_tri, "vi_tri"), 20))])


def u10():
    return U("do-dai-cung-tron-dien-tich-hinh-quat", "H",
             "Nhận biết góc ở tâm, cung bị chắn; tính độ dài cung tròn, diện tích hình quạt tròn, diện tích hình vành khuyên.",
             "Độ dài cung tròn. Diện tích hình quạt tròn", "Cung tròn, hình quạt",
             "Phiếu bài tập Toán 9: góc ở tâm, số đo cung, độ dài cung tròn, diện tích hình quạt tròn, kết quả theo π. 100 câu có đáp án.",
             "l = πRn/180; S quạt = πR²n/360", "Số đo cung nhỏ bằng số đo góc ở tâm chắn cung đó.",
             ["Số đo cung nhỏ bằng số đo góc ở tâm; cả đường tròn là 360°.",
              "Độ dài cung n°: l = πRn/180.",
              "Diện tích hình quạt: S = πR²n/360 = l · R/2."],
             [("R = 6 cm, n = 60°.", ["l = π · 6 · 60/180."], "2π cm."),
              ("R = 6 cm, n = 60°.", ["S = π · 36 · 60/360."], "6π cm².")],
             [("Dùng 360 khi tính độ dài cung", "Độ dài cung dùng 180, diện tích quạt dùng 360."),
              ("Dùng đường kính thay bán kính", "Công thức dùng bán kính R.")],
             [("Vì sao để kết quả theo π?", "Để chính xác; khi cần có thể lấy π ≈ 3,14."),
              ("Hình vành khuyên là gì?", "Phần nằm giữa hai đường tròn đồng tâm: S = π(R² − r²).")],
             [S("Độ dài cung tròn", (mkn(m_cung, "cung"), 20)),
              S("Diện tích hình quạt", (mkn(m_cung, "cung"), 20)),
              S("Luyện tập", (mkn(m_cung, "cung"), 20)),
              S("Luyện tập (tiếp)", (mkn(m_cung, "cung"), 20)),
              S("Luyện tập chung", (mkn(m_cung, "cung"), 20))])


# ------------------------------------------------------------ 11–12. y = ax², phương trình bậc hai
def m_ax2():
    a = Fr(ri(-4, 4), ch([1, 1, 2]))
    if a == 0:
        return None
    k = ri(0, 3)
    if k == 0:
        x = ri(-4, 4)
        return M("Cho hàm số y = %sx². Tính giá trị của y khi x = %s." % (coef(a), sn(x)), sn(a * x * x), [sn(a * x), sn(-a * x * x) if x else sn(1), sn(a * x * x + a)], "y = %s · %s² = %s." % (fq(a), par(x), sn(a * x * x)))
    if k == 1:
        x = ri(1, 4) * ch([1, -1])
        y = a * x * x
        return M("Đồ thị hàm số y = ax² đi qua điểm (%s; %s). Hệ số a bằng" % (sn(x), sn(y)), fq(a), [fq(y / x), fq(-a), fq(y * x * x) if y * x * x != a else fq(a + 1)], "a = y : x² = %s : %d = %s." % (sn(y), x * x, fq(a)))
    if k == 2:
        a2 = ri(-3, 3)
        if a2 == 0:
            return None
        g = plot([(lambda t, a2=a2: a2 * t * t, "#2b6cb0", "")], (-3, 3, 1), (-9, 9, 3) if a2 > 0 else (-9, 9, 3), label="đồ thị hàm số y = ax²")
        return M("Parabol trong hình là đồ thị của hàm số nào?%s" % g, "y = %sx²" % coef(a2), ["y = %sx²" % coef(x) for x in (-a2, 2 * a2 if abs(2 * a2) <= 6 else a2 + 1, Fr(a2, 2))],
                 "Đồ thị đi qua (1; %s) nên a = %s." % (sn(a2), sn(a2)))
    return M("Hàm số y = %sx² có đồ thị là parabol" % coef(a), "Quay bề lõm %s, đỉnh O" % ("lên trên" if a > 0 else "xuống dưới"),
             ["Quay bề lõm %s, đỉnh O" % ("xuống dưới" if a > 0 else "lên trên"), "Là một đường thẳng qua O", "Quay bề lõm %s, đỉnh (0; %s)" % ("lên trên" if a > 0 else "xuống dưới", fq(a))],
             "a %s 0 nên parabol quay bề lõm %s, nhận Oy làm trục đối xứng." % ("&gt;" if a > 0 else "&lt;", "lên trên" if a > 0 else "xuống dưới"))


def coef(a):
    a = Fr(a)
    if a == 1:
        return ""
    if a == -1:
        return MINUS
    return fq(a)


def m_bac_hai():
    k = ri(0, 3)
    x1, x2 = ri(-9, 9), ri(-9, 9)
    a = ch([1, 1, 1, 2])
    b, c = -a * (x1 + x2), a * x1 * x2
    eq = poly([a, b, c]) + " = 0"
    if k == 0:
        if x1 == x2:
            return None
        lo, hi = sorted((x1, x2))
        return M("Giải phương trình %s" % eq, "x₁ = %s; x₂ = %s" % (sn(lo), sn(hi)), ["x₁ = %s; x₂ = %s" % (sn(-hi), sn(-lo)), "x₁ = %s; x₂ = %s" % (sn(lo), sn(-hi)) if lo != -hi else "x = %s" % sn(hi), "Phương trình vô nghiệm"],
                 "Δ = %s; hai nghiệm phân biệt x = %s và x = %s." % (sn(b * b - 4 * a * c), sn(lo), sn(hi)))
    if k == 1:
        return M("Không giải phương trình, tính tổng hai nghiệm của %s." % eq, sn(Fr(-b, a)), [sn(Fr(b, a)), sn(Fr(c, a)), sn(Fr(-c, a)) if c else sn(1)], "Định lí Viète: x₁ + x₂ = −b/a = %s." % sn(Fr(-b, a))) if x1 != x2 else None
    if k == 2:
        return M("Không giải phương trình, tính tích hai nghiệm của %s." % eq, sn(Fr(c, a)), [sn(Fr(-c, a)) if c else sn(1), sn(Fr(-b, a)), sn(Fr(b, a))], "Định lí Viète: x₁x₂ = c/a = %s." % sn(Fr(c, a))) if x1 != x2 else None
    b2, c2 = ri(-9, 9), ri(-9, 9)
    d = b2 * b2 - 4 * c2
    rel = "Có hai nghiệm phân biệt" if d > 0 else "Có nghiệm kép" if d == 0 else "Vô nghiệm"
    return M("Phương trình %s = 0" % poly([1, b2, c2]), rel, [x for x in ("Có hai nghiệm phân biệt", "Có nghiệm kép", "Vô nghiệm", "Có vô số nghiệm") if x != rel],
             "Δ = b² − 4ac = %s." % sn(d))


def u11():
    return U("ham-so-y-ax2", "S",
             "Nhận biết hàm số y = ax² (a ≠ 0); tính giá trị của hàm số; vẽ và nhận dạng đồ thị (parabol); tính đối xứng của đồ thị.",
             "Hàm số y = ax² (a ≠ 0) và đồ thị", "Hàm số y = ax²",
             "Phiếu bài tập Toán 9: hàm số y = ax², giá trị của hàm số, tìm hệ số a, đồ thị parabol, bề lõm, trục đối xứng. 100 câu có hình và đáp án.",
             "Đồ thị y = ax² là parabol đỉnh O", "a > 0 bề lõm hướng lên; a < 0 bề lõm hướng xuống.",
             ["Thay x vào để tính y = ax².",
              "Biết một điểm (x₀; y₀) thuộc đồ thị thì a = y₀ : x₀².",
              "Parabol y = ax² nhận trục Oy làm trục đối xứng, đỉnh là gốc tọa độ O."],
             [("y = 2x², x = −3", ["2 · 9."], "18."),
              ("Qua (2; 8)", ["a = 8 : 4."], "a = 2.")],
             [("Tính 2 · (−3)² = −18", "(−3)² = 9 nên y = 18."),
              ("a = y : x", "a = y : x².")],
             [("Parabol có trong thực tế không?", "Đường đi của quả bóng ném lên, cổng vòm, ăng-ten chảo đều có dạng parabol."),
              ("Vì sao đồ thị đối xứng qua Oy?", "Vì f(x) = f(−x) với mọi x.")],
             [S("Giá trị của hàm số", (mkn(m_ax2, "ax2"), 20)),
              S("Tìm hệ số a", (mkn(m_ax2, "ax2"), 20)),
              S("Đồ thị", (mkn(m_ax2, "ax2"), 20)),
              S("Luyện tập", (mkn(m_ax2, "ax2"), 20)),
              S("Luyện tập chung", (mkn(m_ax2, "ax2"), 20))])


def u12():
    return U("phuong-trinh-bac-hai-dinh-li-viete", "S",
             "Nhận biết phương trình bậc hai một ẩn; giải bằng công thức nghiệm, công thức nghiệm thu gọn; định lí Viète và ứng dụng (tính nhẩm nghiệm, tìm hai số biết tổng và tích).",
             "Phương trình bậc hai. Định lí Viète", "Phương trình bậc hai, Viète",
             "Phiếu bài tập Toán 9: phương trình bậc hai một ẩn, biệt thức Δ, công thức nghiệm, định lí Viète, tổng và tích hai nghiệm. 100 câu có đáp án.",
             "Δ = b² − 4ac; x = (−b ± √Δ)/2a", "Viète: x₁ + x₂ = −b/a; x₁x₂ = c/a.",
             ["Tính Δ = b² − 4ac: Δ &gt; 0 hai nghiệm phân biệt, Δ = 0 nghiệm kép, Δ &lt; 0 vô nghiệm.",
              "Công thức nghiệm: x = (−b ± √Δ) : (2a).",
              "Định lí Viète: x₁ + x₂ = −b/a, x₁ · x₂ = c/a."],
             [("x² − 5x + 6 = 0", ["Δ = 1.", "x = (5 ± 1)/2."], "x = 2; x = 3."),
              ("Tổng hai nghiệm của 2x² − 7x + 3 = 0", ["−b/a = 7/2."], "7/2.")],
             [("Viết x₁ + x₂ = b/a", "Phải có dấu trừ: −b/a."),
              ("Dùng Viète khi phương trình vô nghiệm", "Chỉ dùng khi Δ ≥ 0.")],
             [("Nhẩm nghiệm nhanh thế nào?", "Nếu a + b + c = 0 thì x₁ = 1, x₂ = c/a; nếu a − b + c = 0 thì x₁ = −1, x₂ = −c/a."),
              ("Tìm hai số biết tổng S, tích P?", "Hai số là nghiệm của x² − Sx + P = 0.")],
             [S("Biệt thức Δ", (mkn(m_bac_hai, "bac_hai"), 20)),
              S("Giải phương trình bậc hai", (mkn(m_bac_hai, "bac_hai"), 20)),
              S("Định lí Viète", (mkn(m_bac_hai, "bac_hai"), 20)),
              S("Luyện tập", (mkn(m_bac_hai, "bac_hai"), 20)),
              S("Luyện tập chung", (mkn(m_bac_hai, "bac_hai"), 20))])


# ------------------------------------------------------------ 13–14. Tần số, xác suất
def m_tan_so():
    vals = list(range(ri(5, 7), ri(9, 10) + 1))
    cnt = [ri(1, 9) for _ in vals]
    n = sum(cnt)
    tbl = "<table class='sn-table' style='width:auto;margin:6px 0'><thead><tr><th>Điểm</th>%s</tr></thead><tbody><tr><td>Tần số</td>%s</tr></tbody></table>" % (
        "".join("<th>%d</th>" % v for v in vals), "".join("<td style='text-align:center'>%d</td>" % c for c in cnt))
    k = ri(0, 2)
    i = ri(0, len(vals) - 1)
    pre = "Bảng tần số điểm kiểm tra của một lớp:%s" % tbl
    if k == 0:
        return M(pre + " Lớp có bao nhiêu học sinh?", num(n), [num(n + d) for d in (1, -1, 2, -3)], "Cộng các tần số: %d." % n)
    if k == 1:
        f = Fr(cnt[i] * 100, n)
        try:
            s = dz(f)
        except ValueError:
            s = None
        if s is None:
            return None
        return M(pre + " Tần số tương đối của điểm %d là" % vals[i], s + "%", [dz(Fr(cnt[i], n)) + "%", show(Fr(cnt[i] * 100, n) + 5) + "%", num(cnt[i]) + "%"],
                 "Tần số tương đối = %d : %d · 100%% = %s%%." % (cnt[i], n, s))
    j = cnt.index(max(cnt))
    if cnt.count(max(cnt)) > 1:
        return None
    return M(pre + " Điểm nào có tần số lớn nhất?", "Điểm %d" % vals[j], ["Điểm %d" % v for v in vals if v != vals[j]], "Tần số lớn nhất là %d, ứng với điểm %d." % (cnt[j], vals[j]))


def m_xs9():
    k = ri(0, 3)
    if k == 0:
        s = ri(2, 12)
        c = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == s)
        return M("Gieo hai con xúc xắc cân đối. Xác suất để tổng số chấm bằng %d là" % s, fq(Fr(c, 36)), [fq(Fr(c, 12)), fq(Fr(c + 1, 36)), fq(Fr(1, s))],
                 "Không gian mẫu có 36 kết quả, có %d kết quả có tổng %d: %s." % (c, s, fq(Fr(c, 36))))
    if k == 1:
        cond, c = ch([("hai mặt sấp", 1), ("hai mặt ngửa", 1), ("một sấp một ngửa", 2), ("ít nhất một mặt sấp", 3), ("ít nhất một mặt ngửa", 3)])
        return M("Tung hai đồng xu cân đối. Xác suất của biến cố «%s» là" % cond, fq(Fr(c, 4)), [fq(Fr(c, 3)), fq(Fr(4 - c, 4)) if 4 - c != c else fq(Fr(1, 3)), fq(Fr(c, 2)) if c < 2 else fq(Fr(1, 4))],
                 "Không gian mẫu {SS; SN; NS; NN} có 4 kết quả, %d kết quả thuận lợi." % c)
    if k == 2:
        n = ri(4, 8)
        names = R_sample(["An", "Bình", "Chi", "Dũng", "Hà", "Hùng", "Lan", "Mai"], n)
        tot = n * (n - 1) // 2
        return M("Chọn ngẫu nhiên 2 bạn trong %d bạn %s. Xác suất để chọn được cả %s và %s là" % (n, ", ".join(names), names[0], names[1]), fq(Fr(1, tot)), [fq(Fr(2, tot)), fq(Fr(1, n)), fq(Fr(2, n))],
                 "Có %d cách chọn 2 bạn, chỉ 1 cách chọn đúng hai bạn đó." % tot)
    r, b = ri(1, 4), ri(1, 4)
    tot = (r + b) * (r + b - 1)
    p = Fr(r * (r - 1), tot)
    if p == 0:
        return None
    return M("Hộp có %d bi đỏ và %d bi xanh. Lấy lần lượt 2 viên (không hoàn lại). Xác suất lấy được 2 viên đỏ là" % (r, b), fq(p), [fq(Fr(r * r, (r + b) ** 2)), fq(Fr(r, r + b)), fq(Fr(r * (r - 1), (r + b) * (r + b) ))],
             "Có %d · %d = %d kết quả, %d · %d = %d kết quả thuận lợi." % (r + b, r + b - 1, tot, r, r - 1, r * (r - 1)))


def u13():
    return U("tan-so-va-tan-so-tuong-doi", "T",
             "Xác định tần số, tần số tương đối; lập bảng tần số, bảng tần số tương đối; biểu diễn bằng biểu đồ; bảng tần số ghép nhóm.",
             "Bảng tần số và tần số tương đối", "Tần số, tần số tương đối",
             "Phiếu bài tập Toán 9: bảng tần số, tần số tương đối, đọc bảng, tính phần trăm, giá trị có tần số lớn nhất. 100 câu có đáp án.",
             "Tần số tương đối = tần số : tổng số · 100%", "Tổng các tần số bằng số giá trị của mẫu.",
             ["Tần số của một giá trị là số lần giá trị đó xuất hiện.",
              "Tần số tương đối = tần số : N (thường viết dạng phần trăm).",
              "Tổng các tần số tương đối bằng 100%."],
             [("Điểm 8 xuất hiện 10 lần trong 40 bài.", ["10 : 40 = 0,25."], "25%."),
              ("Tần số 3, 5, 7, 5.", ["3 + 5 + 7 + 5."], "N = 20.")],
             [("Chia tần số cho số giá trị khác nhau", "Phải chia cho tổng số N."),
              ("Nhầm giá trị với tần số", "Giá trị là điểm, tần số là số học sinh đạt điểm đó.")],
             [("Bảng tần số giúp gì?", "Giúp nhìn nhanh dữ liệu phân bố thế nào."),
              ("Khi nào ghép nhóm?", "Khi dữ liệu có nhiều giá trị khác nhau, ví dụ chiều cao học sinh.")],
             [S("Bảng tần số", (mkn(m_tan_so, "tan_so"), 20)),
              S("Tần số tương đối", (mkn(m_tan_so, "tan_so"), 20)),
              S("Luyện tập", (mkn(m_tan_so, "tan_so"), 20)),
              S("Luyện tập (tiếp)", (mkn(m_tan_so, "tan_so"), 20)),
              S("Luyện tập chung", (mkn(m_tan_so, "tan_so"), 20))])


def u14():
    return U("xac-suat-cua-bien-co-trong-mot-so-mo-hinh", "T",
             "Mô tả phép thử, không gian mẫu; tính xác suất của biến cố bằng cách kiểm đếm trong một số mô hình (tung đồng xu, gieo xúc xắc, rút thẻ, lấy bóng).",
             "Phép thử, không gian mẫu, xác suất", "Xác suất trong một số mô hình",
             "Phiếu bài tập Toán 9: phép thử, không gian mẫu, xác suất khi tung hai đồng xu, gieo hai xúc xắc, chọn hai bạn, lấy bi không hoàn lại. 100 câu có đáp án.",
             "P(A) = n(A) : n(Ω)", "Liệt kê không gian mẫu bằng bảng hoặc sơ đồ cây.",
             ["Mô tả phép thử và liệt kê không gian mẫu (dùng bảng hoặc sơ đồ cây).",
              "Đếm các kết quả thuận lợi cho biến cố.",
              "P(A) = n(A) : n(Ω) khi các kết quả đồng khả năng."],
             [("Gieo hai xúc xắc, tổng 7.", ["36 kết quả, 6 kết quả có tổng 7."], "1/6."),
              ("Tung hai đồng xu, hai mặt sấp.", ["Ω = {SS; SN; NS; NN}."], "1/4.")],
             [("Cho SN và NS là một kết quả", "Phải phân biệt đồng xu thứ nhất và thứ hai."),
              ("Không gian mẫu hai xúc xắc có 12 kết quả", "Có 6 · 6 = 36 kết quả.")],
             [("Sơ đồ cây dùng khi nào?", "Khi phép thử gồm nhiều bước liên tiếp."),
              ("Lấy không hoàn lại khác gì có hoàn lại?", "Lần sau còn ít bi hơn nên số kết quả thay đổi.")],
             [S("Tung đồng xu", (mkn(m_xs9, "xs9"), 20)),
              S("Gieo xúc xắc", (mkn(m_xs9, "xs9"), 20)),
              S("Chọn ngẫu nhiên", (mkn(m_xs9, "xs9"), 20)),
              S("Luyện tập", (mkn(m_xs9, "xs9"), 20)),
              S("Luyện tập chung", (mkn(m_xs9, "xs9"), 20))])


# ------------------------------------------------------------ 15. Góc nội tiếp
def m_noi_tiep():
    k = ri(0, 3)
    if k == 0:
        a = ri(10, 170) * 2
        if a >= 360:
            return None
        return M("Góc nội tiếp chắn cung có số đo %d°. Số đo góc nội tiếp đó là" % a, deg(a // 2), [deg(a) if a < 360 else None, deg(180 - a // 2), deg(a // 4) if a % 4 == 0 else deg(a // 2 + 10)],
                 "Góc nội tiếp bằng nửa số đo cung bị chắn: %d° : 2." % a)
    if k == 1:
        a = ri(40, 140)
        return M("Tứ giác ABCD nội tiếp đường tròn, góc A = %d°. Góc C bằng" % a, deg(180 - a), [deg(a), deg(360 - a), deg(90 - a // 2)], "Tứ giác nội tiếp có tổng hai góc đối bằng 180°.")
    if k == 2:
        a = ri(15, 75)
        return M("AB là đường kính của đường tròn (O), C là điểm trên đường tròn, góc CAB = %d°. Góc CBA bằng" % a, deg(90 - a), [deg(180 - a), deg(a), deg(2 * a) if 2 * a < 180 else deg(a // 2)],
                 "Góc nội tiếp chắn nửa đường tròn là góc vuông nên ACB = 90°; CBA = 90° − %d°." % a)
    n = ch([5, 6, 8, 9, 10, 12, 15, 18, 20])
    return M("Mỗi góc trong của đa giác đều %d cạnh bằng" % n, deg(Fr((n - 2) * 180, n)) if (n - 2) * 180 % n == 0 else deg(Fr((n - 2) * 180, n)),
             [deg(Fr(360, n)), deg(Fr((n - 2) * 180, n) + 10), deg((n - 2) * 180)], "Tổng các góc trong là (%d − 2) · 180° = %d°; mỗi góc: %d° : %d." % (n, (n - 2) * 180, (n - 2) * 180, n))


NT9 = [("Góc nội tiếp chắn nửa đường tròn là", "Góc vuông", ["Góc nhọn", "Góc tù", "Góc bẹt"], "Chắn cung 180° nên bằng 90°."),
       ("Các góc nội tiếp cùng chắn một cung thì", "Bằng nhau", ["Bù nhau", "Phụ nhau", "Gấp đôi nhau"], "Cùng bằng nửa số đo cung."),
       ("Tứ giác nội tiếp đường tròn có tổng hai góc đối bằng", "180°", ["90°", "360°", "270°"], "Tính chất tứ giác nội tiếp."),
       ("Hình nào sau đây luôn nội tiếp được đường tròn?", "Hình chữ nhật", ["Hình thoi", "Hình bình hành", "Hình thang vuông"], "Hình chữ nhật có hai góc đối bù nhau."),
       ("Tâm đường tròn ngoại tiếp tam giác là giao điểm của", "Ba đường trung trực", ["Ba đường trung tuyến", "Ba đường phân giác", "Ba đường cao"], "Tâm cách đều ba đỉnh."),
       ("Tâm đường tròn ngoại tiếp tam giác vuông nằm ở", "Trung điểm cạnh huyền", ["Đỉnh góc vuông", "Trọng tâm", "Bên ngoài tam giác"], "Vì góc vuông chắn nửa đường tròn.")]


def u15():
    return U("goc-noi-tiep-tu-giac-noi-tiep", "H",
             "Nhận biết góc nội tiếp và mối liên hệ với cung bị chắn; đường tròn ngoại tiếp, nội tiếp tam giác; tứ giác nội tiếp; đa giác đều.",
             "Góc nội tiếp. Tứ giác nội tiếp. Đa giác đều", "Góc nội tiếp, tứ giác nội tiếp",
             "Phiếu bài tập Toán 9: góc nội tiếp, cung bị chắn, góc chắn nửa đường tròn, tứ giác nội tiếp, đường tròn ngoại tiếp, đa giác đều. 100 câu có đáp án.",
             "Góc nội tiếp = nửa số đo cung bị chắn", "Tứ giác nội tiếp: tổng hai góc đối bằng 180°.",
             ["Góc nội tiếp có đỉnh nằm trên đường tròn, số đo bằng nửa số đo cung bị chắn.",
              "Góc nội tiếp chắn nửa đường tròn là góc vuông.",
              "Tứ giác nội tiếp có tổng hai góc đối bằng 180°; đa giác đều n cạnh có mỗi góc bằng (n − 2) · 180° : n."],
             [("Cung 140°", ["140° : 2."], "Góc nội tiếp 70°."),
              ("Tứ giác nội tiếp có A = 110°.", ["C = 180° − 110°."], "70°.")],
             [("Cho góc nội tiếp bằng số đo cung", "Góc nội tiếp chỉ bằng một nửa."),
              ("Cho hai góc kề nhau của tứ giác nội tiếp bù nhau", "Hai góc đối mới bù nhau.")],
             [("Góc ở tâm và góc nội tiếp cùng chắn một cung liên hệ thế nào?", "Góc ở tâm gấp đôi góc nội tiếp."),
              ("Lục giác đều có mỗi góc bao nhiêu độ?", "120°.")],
             [S("Góc nội tiếp", (mkn(m_noi_tiep, "noi_tiep"), 20)),
              S("Góc chắn nửa đường tròn", (mkn(m_noi_tiep, "noi_tiep"), 20)),
              S("Tứ giác nội tiếp", (mkn(bank(NT9), "nt9"), 6), (mkn(m_noi_tiep, "noi_tiep"), 14)),
              S("Đa giác đều", (mkn(m_noi_tiep, "noi_tiep"), 20)),
              S("Luyện tập chung", (mkn(m_noi_tiep, "noi_tiep"), 20))])


# ------------------------------------------------------------ 16. Hình trụ, hình nón, hình cầu
def m_khoi_tron():
    k = ri(0, 5)
    r, h = ri(1, 10), ri(2, 15)
    if k == 0:
        return M("Hình trụ có bán kính đáy %d cm, chiều cao %d cm. Tính diện tích xung quanh." % (r, h), pi(2 * r * h, "cm²"), [pi(x, "cm²") for x in (r * h, r * r * h, 2 * r * h + 2 * r * r)],
                 "Sxq = 2πrh = 2π · %d · %d = %s." % (r, h, pi(2 * r * h, "cm²")))
    if k == 1:
        return M("Hình trụ có bán kính đáy %d cm, chiều cao %d cm. Tính thể tích." % (r, h), pi(r * r * h, "cm³"), [pi(x, "cm³") for x in (2 * r * h, Fr(r * r * h, 3), r * h)],
                 "V = πr²h = π · %d · %d = %s." % (r * r, h, pi(r * r * h, "cm³")))
    if k == 2:
        a, b, c = ch(TRIPLES)
        return M("Hình nón có bán kính đáy %d cm, đường sinh %d cm. Tính diện tích xung quanh." % (a, c), pi(a * c, "cm²"), [pi(x, "cm²") for x in (2 * a * c, a * b, a * a * c)],
                 "Sxq = πrl = π · %d · %d = %s." % (a, c, pi(a * c, "cm²")))
    if k == 3:
        if (r * r * h) % 3:
            return None
        return M("Hình nón có bán kính đáy %d cm, chiều cao %d cm. Tính thể tích." % (r, h), pi(Fr(r * r * h, 3), "cm³"), [pi(x, "cm³") for x in (r * r * h, Fr(r * h, 3), Fr(r * r * h, 2))],
                 "V = 1/3 πr²h = 1/3 · π · %d · %d = %s." % (r * r, h, pi(Fr(r * r * h, 3), "cm³")))
    if k == 4:
        return M("Tính diện tích mặt cầu có bán kính %d cm." % r, pi(4 * r * r, "cm²"), [pi(x, "cm²") for x in (2 * r * r, Fr(4 * r ** 3, 3), r * r)],
                 "S = 4πR² = 4π · %d = %s." % (r * r, pi(4 * r * r, "cm²")))
    return M("Tính thể tích hình cầu có bán kính %d cm." % r, pi(Fr(4 * r ** 3, 3), "cm³"), [pi(x, "cm³") for x in (4 * r * r, Fr(r ** 3, 3), 4 * r ** 3)],
             "V = 4/3 πR³ = 4/3 · π · %d = %s." % (r ** 3, pi(Fr(4 * r ** 3, 3), "cm³")))


def u16():
    return U("hinh-tru-hinh-non-hinh-cau", "H",
             "Mô tả hình trụ, hình nón, hình cầu; tính diện tích xung quanh của hình trụ, hình nón, diện tích mặt cầu; tính thể tích hình trụ, hình nón, hình cầu; giải bài toán thực tế.",
             "Hình trụ, hình nón, hình cầu", "Hình trụ, hình nón, hình cầu",
             "Phiếu bài tập Toán 9: diện tích xung quanh và thể tích hình trụ, hình nón, diện tích mặt cầu, thể tích hình cầu, kết quả theo π. 100 câu có đáp án.",
             "V trụ = πr²h; V nón = 1/3 πr²h; V cầu = 4/3 πR³", "Sxq trụ = 2πrh; Sxq nón = πrl; S cầu = 4πR².",
             ["Hình trụ: Sxq = 2πrh, V = πr²h.",
              "Hình nón: Sxq = πrl (l là đường sinh), V = 1/3 πr²h.",
              "Hình cầu: S = 4πR², V = 4/3 πR³."],
             [("Trụ r = 3, h = 5.", ["V = π · 9 · 5."], "45π cm³."),
              ("Cầu R = 3.", ["V = 4/3 · π · 27."], "36π cm³.")],
             [("Quên 1/3 khi tính thể tích hình nón", "V nón = 1/3 V trụ cùng đáy, cùng chiều cao."),
              ("Dùng chiều cao thay cho đường sinh khi tính Sxq nón", "Sxq nón = πrl với l là đường sinh.")],
             [("Đường sinh của hình nón là gì?", "Đoạn nối đỉnh với một điểm trên đường tròn đáy: l = √(r² + h²)."),
              ("Quả bóng có diện tích bề mặt bao nhiêu?", "S = 4πR²; ví dụ R = 11 cm thì S ≈ 1520 cm².")],
             [S("Hình trụ", (mkn(m_khoi_tron, "khoi_tron"), 20)),
              S("Hình nón", (mkn(m_khoi_tron, "khoi_tron"), 20)),
              S("Hình cầu", (mkn(m_khoi_tron, "khoi_tron"), 20)),
              S("Luyện tập", (mkn(m_khoi_tron, "khoi_tron"), 20)),
              S("Luyện tập chung", (mkn(m_khoi_tron, "khoi_tron"), 20))])


UNITS = [u1, u2, u3, u4, u5, u6, u7, u8, u9, u10, u11, u12, u13, u14, u15, u16]
