# -*- coding: utf-8 -*-
"""
Việt Nam / Toán / Lớp 6（SGK Toán 6 Kết nối tri thức với cuộc sống の順）。
Tập hợp, số tự nhiên, lũy thừa, chia hết, số nguyên tố, ƯCLN – BCNN, số nguyên, hình phẳng, đối xứng,
phân số, số thập phân, tỉ số phần trăm, điểm – đường thẳng – đoạn thẳng, góc, dữ liệu, xác suất thực nghiệm.
"""
import math
from fractions import Fraction as Fr
import gen_au_maths_y5_angles as AU
from vn_hs import (M, U, S, bank, mkn, ri, ch, name, two_names, num, cap, pic, fig, sn, par, fq, dz, sd, pw, sup,
                   is_prime, factor, fac_s, setstr, R_sample, MINUS, NB, dong)
from vn_common import bieu_do_cot


# ------------------------------------------------------------ 1. Tập hợp. Số tự nhiên
def m_tap_hop():
    a, b = ri(0, 30), 0
    b = a + ri(3, 7)
    lo_s, hi_s = ch([("&lt;", "&lt;"), ("≤", "&lt;"), ("&lt;", "≤"), ("≤", "≤")])
    xs = [x for x in range(a, b + 1) if (lo_s == "≤" or x > a) and (hi_s == "≤" or x < b)]
    q0 = "Cho A = {x ∈ ℕ | %d %s x %s %d}." % (a, lo_s, hi_s, b)
    if ri(0, 1):
        return M(q0 + " Tập hợp A có bao nhiêu phần tử?", num(len(xs)), [num(len(xs) + d) for d in (1, -1, 2)],
                 "A = %s, có %d phần tử." % (setstr(xs), len(xs)))
    alt = [x for x in range(a, b + 1)]
    return M(q0 + " Viết tập hợp A bằng cách liệt kê các phần tử.", "A = " + setstr(xs),
             ["A = " + setstr(alt), "A = " + setstr(xs[1:] + [xs[-1] + 1]), "A = " + setstr(xs[:-1]), "A = " + setstr([xs[0] - 1] + xs) if xs[0] > 0 else None],
             "Dấu «&lt;» không lấy số ở đầu mút, dấu «≤» có lấy. A = %s." % setstr(xs))


ROMAN = [(10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]


def roman(n):
    s = ""
    for v, r in ROMAN:
        while n >= v:
            s += r
            n -= v
    return s


def m_la_ma():
    n = ri(1, 30)
    wrong = {4: "IIII", 9: "VIIII", 14: "XIIII", 19: "XVIIII", 24: "XXIIII", 29: "XXVIIII"}
    if ri(0, 1):
        c = [roman(n + d) for d in (1, -1, 2, 10) if 0 < n + d <= 39] + [wrong.get(n)]
        return M("Số %d viết bằng chữ số La Mã là" % n, roman(n), c,
                 "%d = %s." % (n, roman(n)))
    return M("Số La Mã %s có giá trị là" % roman(n), num(n), [num(n + d) for d in (1, -1, 2, -2, 4, -4) if n + d > 0],
             "%s = %d." % (roman(n), n))


HANG6 = ["đơn vị", "chục", "trăm", "nghìn", "chục nghìn", "trăm nghìn", "triệu", "chục triệu", "trăm triệu"]


def m_gia_tri():
    n = ri(10 ** 5, 10 ** 9 - 1)
    s = str(n)
    i = ri(0, len(s) - 2)
    d = int(s[i])
    p = len(s) - 1 - i
    if d == 0 or s.count(s[i]) > 1:
        return None
    v = d * 10 ** p
    return M("Trong số %s, chữ số %d có giá trị là" % (num(n), d), num(v), [num(v // 10), num(v * 10), num(d * 10 ** (p - 2)) if p >= 2 else num(d)],
             "Chữ số %d ở hàng %s nên có giá trị %s." % (d, HANG6[p], num(v)))


def m_lien():
    n = ri(100, 99999)
    k = ri(0, 3)
    if k == 0:
        return M("Số liền sau của %s là" % num(n), num(n + 1), [num(n - 1), num(n + 10), num(n + 2)], "Số liền sau lớn hơn 1 đơn vị.")
    if k == 1:
        return M("Số liền trước của %s là" % num(n), num(n - 1), [num(n + 1), num(n - 10), num(n - 2)], "Số liền trước nhỏ hơn 1 đơn vị.")
    if k == 2:
        e = n + (2 if n % 2 == 0 else 1)
        return M("Số chẵn liền sau của %s là" % num(n), num(e), [num(n + 1) if n % 2 == 0 else num(n + 3), num(e - 2) if e - 2 != n else num(e + 4), num(e + 2)],
                 "Hai số chẵn liên tiếp hơn kém nhau 2 đơn vị.")
    a = ri(10, 999)
    b = a + ri(5, 60)
    return M("Có bao nhiêu số tự nhiên x thỏa mãn %d ≤ x ≤ %d?" % (a, b), num(b - a + 1), [num(b - a), num(b - a + 2), num(b - a - 1)],
             "Số các số = %d − %d + 1 = %d." % (b, a, b - a + 1))


def u1():
    return U("tap-hop-cac-so-tu-nhien", "S",
             "Sử dụng thuật ngữ tập hợp, phần tử; kí hiệu ∈, ∉; mô tả tập hợp bằng liệt kê hoặc chỉ ra tính chất đặc trưng; đọc, viết số tự nhiên, cấu tạo thập phân; số La Mã.",
             "Tập hợp. Tập hợp các số tự nhiên", "Tập hợp, số tự nhiên",
             "Phiếu bài tập Toán 6: tập hợp, phần tử, liệt kê phần tử, số tự nhiên, giá trị chữ số, số La Mã. 100 câu trắc nghiệm có đáp án.",
             "ℕ = {0; 1; 2; 3; …}; ℕ* bỏ số 0", "Dấu &lt; không lấy đầu mút, dấu ≤ có lấy đầu mút.".replace("&lt;", "<"),
             ["Mô tả tập hợp bằng cách liệt kê các phần tử trong dấu { }, ngăn cách bởi dấu chấm phẩy.",
              "Đọc kĩ điều kiện: «&lt;» không lấy số ở đầu mút, «≤» có lấy.",
              "Giá trị của chữ số = chữ số × giá trị của hàng (đơn vị, chục, trăm, …)."],
             [("Cho A = {x ∈ ℕ | 3 &lt; x ≤ 7}. Liệt kê A.", ["Lấy các số lớn hơn 3 và không vượt quá 7."], "A = {4; 5; 6; 7}."),
              ("Viết số 24 bằng chữ số La Mã.", ["24 = 10 + 10 + 4 = X + X + IV."], "XXIV.")],
             [("Viết A = {3; 4; 5; 6; 7} khi điều kiện là 3 &lt; x ≤ 7", "Bỏ số 3 vì 3 không lớn hơn 3."),
              ("Viết 4 là IIII", "Số 4 viết là IV (5 − 1).")],
             [("ℕ và ℕ* khác nhau thế nào?", "ℕ gồm cả số 0, còn ℕ* là tập hợp các số tự nhiên khác 0."),
              ("Một tập hợp có thể không có phần tử nào không?", "Có, đó là tập hợp rỗng.")],
             [S("Tập hợp", (mkn(m_tap_hop, "tap_hop"), 20)),
              S("Số La Mã", (mkn(m_la_ma, "la_ma"), 20)),
              S("Giá trị của chữ số", (mkn(m_gia_tri, "gia_tri"), 20)),
              S("Số liền trước, liền sau", (mkn(m_lien, "lien"), 20)),
              S("Luyện tập chung", (mkn(m_tap_hop, "tap_hop"), 7), (mkn(m_la_ma, "la_ma"), 6), (mkn(m_gia_tri, "gia_tri"), 7))])


# ------------------------------------------------------------ 2. Phép tính, lũy thừa, thứ tự thực hiện
def m_luy_thua():
    k = ri(0, 3)
    a = ri(2, 9)
    if k == 0:
        n = ri(2, 5 if a <= 5 else 3)
        return M("Tính giá trị của %s." % pw(a, n), num(a ** n), [num(a * n), num(a ** (n + 1)), num(a ** n + a), num(n ** a) if n ** a != a ** n else None],
                 "%s = %s = %s." % (pw(a, n), " · ".join([str(a)] * n), num(a ** n)))
    m, n = ri(2, 9), ri(2, 9)
    if k == 1:
        return M("Viết kết quả dưới dạng một lũy thừa: %s · %s" % (pw(a, m), pw(a, n)), pw(a, m + n),
                 [pw(a, m * n), pw(a * a, m + n), pw(a, abs(m - n)) if m != n else pw(a, m + n + 1)], "Nhân hai lũy thừa cùng cơ số: giữ cơ số, cộng số mũ.")
    if k == 2:
        if m <= n:
            m, n = n + ri(1, 4), m
        return M("Viết kết quả dưới dạng một lũy thừa: %s : %s" % (pw(a, m), pw(a, n)), pw(a, m - n),
                 [pw(a, m + n), pw(1, m - n), pw(a, m // n) if m % n == 0 and m // n != m - n else pw(a, m - n + 1)], "Chia hai lũy thừa cùng cơ số: giữ cơ số, trừ số mũ.")
    n = ri(3, 6)
    return M("Viết gọn tích %s bằng lũy thừa." % " · ".join([str(a)] * n), pw(a, n), [pw(n, a), "%d · %d" % (a, n), pw(a, n - 1)],
             "Có %d thừa số %d nên viết là %s." % (n, a, pw(a, n)))


def m_thu_tu():
    a, b, c, d = ri(2, 30), ri(2, 12), ri(2, 12), ri(1, 20)
    k = ri(0, 3)
    if k == 0:
        v = a + b * c
        return M("Tính: %d + %d · %d" % (a, b, c), num(v), [num((a + b) * c), num(v + 1), num(a * b + c)], "Nhân trước, cộng sau: %d + %d = %d." % (a, b * c, v))
    if k == 1:
        v = (a + b) * c - d
        return M("Tính: (%d + %d) · %d − %d" % (a, b, c, d), num(v), [num(a + b * c - d), num((a + b) * (c - d)) if c > d else num(v + d + d), num(v + 10)],
                 "Trong ngoặc trước: %d · %d − %d = %d." % (a + b, c, d, v))
    if k == 2:
        e = ri(2, 3)
        v = a * pw_v(b, e) if False else a + b ** e * c
        return M("Tính: %d + %s · %d" % (a, pw(b, e), c), num(v), [num((a + b ** e) * c), num(a + b * e * c), num(v - c)],
                 "Lũy thừa trước, rồi nhân, cuối cùng cộng: %d + %d · %d = %s." % (a, b ** e, c, num(v)))
    x = b * c
    v = 100 - (a + x) if a + x < 100 else None
    if v is None:
        return None
    return M("Tính: 100 − [%d + %d · %d]" % (a, b, c), num(v), [num(100 - a + x), num((100 - a - b) * c) if 100 - a - b > 0 else num(v + 2), num(v + 1)],
             "Trong ngoặc vuông: %d + %d = %d; 100 − %d = %d." % (a, x, a + x, a + x, v))


def pw_v(a, e):
    return a ** e


def m_tim_x():
    x = ri(2, 60)
    a, b = ri(2, 9), ri(1, 50)
    k = ri(0, 2)
    if k == 0:
        return M("Tìm x, biết %d · x + %d = %s" % (a, b, num(a * x + b)), num(x), [num(x + 1), num((a * x + b) // a), num(x * a)] if (a * x + b) // a != x else [num(x + 1), num(x - 1), num(a * x)],
                 "%d · x = %s − %d = %s; x = %s : %d = %d." % (a, num(a * x + b), b, num(a * x), num(a * x), a, x))
    if k == 1:
        c = x * a
        return M("Tìm x, biết (x + %d) : %d = %d" % (b, a, x + b if False else (x + b)) if False else "Tìm x, biết (x + %d) · %d = %s" % (b, a, num((x + b) * a)), num(x),
                 [num(x + b), num(x + 2 * b), num((x + b) * a - b)], "x + %d = %s : %d = %d; x = %d." % (b, num((x + b) * a), a, x + b, x))
    return M("Tìm x, biết %s − x = %d" % (num(x + b + 10), b + 10), num(x), [num(x + 2 * (b + 10)), num(x + 1), num(x - 1)],
             "x = %s − %d = %d." % (num(x + b + 10), b + 10, x))


def m_nhanh():
    k = ri(0, 2)
    if k == 0:
        a = ri(11, 99)
        p, q = ch([(4, 25), (2, 50), (8, 125), (5, 20)])
        return M("Tính nhanh: %d · %d · %d" % (q, a, p), num(a * p * q), [num(a * (p + q)), num(a * p * q // 10), num(a * p * q + a)],
                 "Nhóm %d · %d = %d, rồi nhân với %d." % (q, p, p * q, a))
    a = ri(12, 99)
    b, c = ri(11, 89), 0
    c = 100 - b
    return M("Tính nhanh: %d · %d + %d · %d" % (a, b, a, c), num(a * 100), [num(a * 100 + a), num(a * b + c), num(a * 10)],
             "Đặt thừa số chung: %d · (%d + %d) = %d · 100 = %s." % (a, b, c, a, num(a * 100)))


def u2():
    return U("phep-tinh-voi-so-tu-nhien-luy-thua", "S",
             "Thực hiện các phép tính cộng, trừ, nhân, chia trong tập hợp số tự nhiên; tính chất phép tính; lũy thừa với số mũ tự nhiên; nhân, chia hai lũy thừa cùng cơ số; thứ tự thực hiện các phép tính.",
             "Phép tính với số tự nhiên. Lũy thừa", "Lũy thừa, thứ tự phép tính",
             "Phiếu bài tập Toán 6: lũy thừa với số mũ tự nhiên, nhân chia lũy thừa cùng cơ số, thứ tự thực hiện phép tính, tìm x, tính nhanh. 100 câu có đáp án.",
             "aᵐ · aⁿ = aᵐ⁺ⁿ; aᵐ : aⁿ = aᵐ⁻ⁿ", "Thứ tự: ngoặc → lũy thừa → nhân, chia → cộng, trừ.",
             ["Lũy thừa aⁿ là tích của n thừa số a.",
              "Nhân hai lũy thừa cùng cơ số: giữ nguyên cơ số, cộng các số mũ; chia: trừ các số mũ.",
              "Thứ tự thực hiện: trong ngoặc trước; lũy thừa → nhân, chia → cộng, trừ."],
             [("Tính 2³ · 5", ["2³ = 8.", "8 · 5 = 40."], "40."),
              ("Viết 3⁴ · 3² dưới dạng lũy thừa.", ["Cộng số mũ: 4 + 2 = 6."], "3⁶.")],
             [("2³ = 6 (lấy 2 nhân 3)", "2³ = 2 · 2 · 2 = 8."),
              ("Tính 5 + 3 · 4 = 32 (cộng trước)", "Nhân trước: 5 + 12 = 17.")],
             [("a⁰ bằng bao nhiêu?", "Quy ước a⁰ = 1 với a ≠ 0."),
              ("Vì sao phải theo thứ tự thực hiện?", "Để mọi người tính cùng một biểu thức đều ra cùng một kết quả.")],
             [S("Lũy thừa", (mkn(m_luy_thua, "luy_thua"), 20)),
              S("Thứ tự thực hiện phép tính", (mkn(m_thu_tu, "thu_tu"), 20)),
              S("Tìm x", (mkn(m_tim_x, "tim_x"), 20)),
              S("Tính nhanh", (mkn(m_nhanh, "nhanh"), 20)),
              S("Luyện tập chung", (mkn(m_luy_thua, "luy_thua"), 7), (mkn(m_thu_tu, "thu_tu"), 7), (mkn(m_tim_x, "tim_x"), 6))])


# ------------------------------------------------------------ 3. Dấu hiệu chia hết
def m_chia_het():
    k = ch([2, 3, 5, 9])
    xs = set()
    good = None
    while good is None:
        n = ri(100, 9999)
        if n % k == 0:
            good = n
    while len(xs) < 3:
        n = ri(100, 9999)
        if n % k:
            xs.add(n)
    return M("Trong các số %s, số nào chia hết cho %d?" % (", ".join(num(x) for x in sorted(list(xs) + [good])), k), num(good), [num(x) for x in sorted(xs)],
             {2: "Số chia hết cho 2 có chữ số tận cùng là 0, 2, 4, 6, 8.", 5: "Số chia hết cho 5 có chữ số tận cùng là 0 hoặc 5.",
              3: "Số chia hết cho 3 có tổng các chữ số chia hết cho 3.", 9: "Số chia hết cho 9 có tổng các chữ số chia hết cho 9."}[k] + " Đó là %s." % num(good))


def m_thay_sao():
    k = ch([3, 9, 5, 2])
    d = ri(3, 4)
    s = list(str(ri(10 ** (d - 1), 10 ** d - 1)))
    i = ri(1, d - 1) if k in (3, 9) else d - 1
    s[i] = "*"
    pat = "".join(s)
    ok = [x for x in range(10) if int(pat.replace("*", str(x))) % k == 0]
    if len(ok) != 1:
        return None
    x = ok[0]
    return M("Thay * bởi chữ số nào để số %s chia hết cho %d?" % (pat, k), str(x), [str(y) for y in range(10) if y != x][ri(0, 6):][:3],
             "Thử từng chữ số: %s chia hết cho %d." % (pat.replace("*", str(x)), k))


def m_tong_ch():
    k = ch([3, 4, 5, 6, 7, 8, 9])
    good = None
    xs = []
    tries = 0
    while len(xs) < 3 or good is None:
        tries += 1
        a, b = ri(2, 30) * k + ri(0, k - 1), ri(2, 30) * k + ri(0, k - 1)
        s = "%d + %d" % (a, b)
        if (a + b) % k == 0 and a % k:
            good = good or s
        elif (a + b) % k and s not in xs:
            xs.append(s)
        if tries > 400:
            return None
    opts = R_sample([good] + xs[:3], 4)
    return M("Trong các tổng %s, tổng nào chia hết cho %d?" % ("; ".join(opts), k), good, xs[:3],
             "Tính tổng rồi kiểm tra: %s = %d chia hết cho %d." % (good, eval(good), k))


def u3():
    return U("dau-hieu-chia-het", "S",
             "Nhận biết quan hệ chia hết, tính chất chia hết của một tổng; vận dụng dấu hiệu chia hết cho 2, 5, 9, 3.",
             "Quan hệ chia hết. Dấu hiệu chia hết cho 2, 3, 5, 9", "Dấu hiệu chia hết",
             "Phiếu bài tập Toán 6: dấu hiệu chia hết cho 2, 5, 3, 9, tìm chữ số thay dấu *, tính chất chia hết của một tổng. 100 câu có đáp án.",
             "Chia hết cho 9 khi tổng các chữ số chia hết cho 9", "Chia hết cho 2: tận cùng chẵn; cho 5: tận cùng 0 hoặc 5.",
             ["Chia hết cho 2: chữ số tận cùng 0, 2, 4, 6, 8. Chia hết cho 5: tận cùng 0 hoặc 5.",
              "Chia hết cho 3 (cho 9): tổng các chữ số chia hết cho 3 (cho 9).",
              "Nếu mọi số hạng chia hết cho m thì tổng chia hết cho m."],
             [("Số 3456 có chia hết cho 9 không?", ["3 + 4 + 5 + 6 = 18 chia hết cho 9."], "Có."),
              ("Thay * để 4*5 chia hết cho 9.", ["4 + * + 5 chia hết cho 9.", "* = 0 hoặc 9."], "* = 0 hoặc * = 9.")],
             [("Xét chữ số tận cùng để biết chia hết cho 3", "Với 3 và 9 phải xét tổng các chữ số."),
              ("Số chia hết cho 3 thì chia hết cho 9", "Ngược lại mới đúng: chia hết cho 9 thì chia hết cho 3.")],
             [("Số chia hết cho cả 2 và 5 có đặc điểm gì?", "Có chữ số tận cùng là 0."),
              ("Một tổng có thể chia hết cho m dù các số hạng không chia hết không?", "Có thể, ví dụ 7 + 5 = 12 chia hết cho 3.")],
             [S("Dấu hiệu chia hết", (mkn(m_chia_het, "chia_het"), 20)),
              S("Tìm chữ số", (mkn(m_thay_sao, "thay_sao"), 20)),
              S("Tính chất chia hết của một tổng", (mkn(m_tong_ch, "tong_ch"), 20)),
              S("Luyện tập", (mkn(m_chia_het, "chia_het"), 10), (mkn(m_thay_sao, "thay_sao"), 10)),
              S("Luyện tập chung", (mkn(m_chia_het, "chia_het"), 7), (mkn(m_thay_sao, "thay_sao"), 7), (mkn(m_tong_ch, "tong_ch"), 6))])


# ------------------------------------------------------------ 4. Số nguyên tố
def m_snt():
    p = ch([x for x in range(11, 200) if is_prime(x)])
    xs = set()
    while len(xs) < 3:
        x = ri(10, 200)
        if not is_prime(x) and x % 2:
            xs.add(x)
    allx = sorted(list(xs) + [p])
    return M("Trong các số %s, số nào là số nguyên tố?" % ", ".join(num(x) for x in allx), num(p), [num(x) for x in sorted(xs)],
             "%s chỉ có hai ước là 1 và chính nó. Các số còn lại có thêm ước khác (ví dụ %s)." % (num(p), "; ".join("%d = %s" % (x, fac_s(factor(x))) for x in sorted(xs))))


def m_ptich():
    ps = [2, 3, 5, 7, 11]
    n = 1
    f = {}
    for _ in range(ri(3, 5)):
        p = ch(ps[:4])
        n *= p
        f[p] = f.get(p, 0) + 1
    if n > 2000 or len(f) < 2:
        return None
    ks = sorted(f)
    w1 = dict(f)
    w1[ks[0]] += 1
    w2 = dict(f)
    w2[ks[-1]] = max(1, w2[ks[-1]] - 1) if w2[ks[-1]] > 1 else w2[ks[-1]] + 1
    w3 = {}
    for p, e in f.items():
        w3[p] = e
    if 3 in w3 and 2 in w3:
        w3[2], w3[3] = w3[3], w3[2]
    else:
        w3[ks[0]] = w3[ks[0]] + 2
    return M("Phân tích số %s ra thừa số nguyên tố." % num(n), fac_s(f), [fac_s(w1), fac_s(w2), fac_s(w3)],
             "Chia lần lượt cho các số nguyên tố từ nhỏ đến lớn: %s = %s." % (num(n), fac_s(f)))


def m_uoc():
    n = ch([12, 15, 16, 18, 20, 24, 28, 30, 32, 36, 40, 42, 45, 48, 50, 54, 56, 60, 63, 64, 72, 80, 84, 90, 96, 100])
    k = ri(0, 2)
    ds = [d for d in range(1, n + 1) if n % d == 0]
    if k == 0:
        return M("Số %d có bao nhiêu ước?" % n, num(len(ds)), [num(len(ds) + d) for d in (1, -1, 2, -2)],
                 "Ư(%d) = %s, có %d ước." % (n, setstr(ds), len(ds)))
    if k == 1:
        bad = ds[:-1] if len(ds) > 3 else ds + [n * 2]
        return M("Tập hợp Ư(%d) là" % n, setstr(ds), [setstr(ds[1:]), setstr(ds[:-1]), setstr(ds[:len(ds) // 2])],
                 "Ước của %d là các số chia hết %d, kể cả 1 và %d." % (n, n, n))
    m = ri(3, 12)
    N = ch([30, 40, 50, 60])
    bs = [x for x in range(0, N, m)]
    if len(bs) < 3:
        return None
    return M("Tập hợp các bội của %d nhỏ hơn %d là" % (m, N), setstr(bs), [setstr(bs[1:]), setstr(bs + [bs[-1] + m]), setstr([x for x in range(m, N + 1, m)]) if N % m == 0 else setstr(bs[:-1])],
             "Lấy %d nhân lần lượt với 0; 1; 2; … đến khi vượt quá %d (nhớ có số 0)." % (m, N))


def u4():
    return U("so-nguyen-to-uoc-va-boi", "S",
             "Nhận biết ước và bội; số nguyên tố, hợp số; phân tích một số tự nhiên lớn hơn 1 thành tích các thừa số nguyên tố.",
             "Ước và bội. Số nguyên tố", "Số nguyên tố, ước và bội",
             "Phiếu bài tập Toán 6: ước và bội, tìm tập hợp ước, bội, số nguyên tố và hợp số, phân tích một số ra thừa số nguyên tố. 100 câu có đáp án.",
             "Số nguyên tố chỉ có hai ước: 1 và chính nó", "Số 0 và số 1 không phải số nguyên tố cũng không phải hợp số.",
             ["Nếu a chia hết cho b thì a là bội của b, b là ước của a.",
              "Số nguyên tố là số lớn hơn 1, chỉ có hai ước là 1 và chính nó; hợp số có nhiều hơn hai ước.",
              "Phân tích ra thừa số nguyên tố: chia lần lượt cho 2, 3, 5, 7, … rồi viết gọn bằng lũy thừa."],
             [("Phân tích 120 ra thừa số nguyên tố.", ["120 = 2 · 60 = 2 · 2 · 30 = 2 · 2 · 2 · 15 = 2³ · 3 · 5."], "120 = 2³ · 3 · 5."),
              ("Tìm Ư(12).", ["12 chia hết cho 1, 2, 3, 4, 6, 12."], "Ư(12) = {1; 2; 3; 4; 6; 12}.")],
             [("Cho 1 là số nguyên tố", "Số 1 chỉ có một ước nên không phải số nguyên tố."),
              ("Quên số 0 trong tập hợp bội", "0 là bội của mọi số khác 0.")],
             [("Có bao nhiêu số nguyên tố chẵn?", "Chỉ có một: số 2."),
              ("Làm sao kiểm tra nhanh một số có phải số nguyên tố?", "Thử chia cho các số nguyên tố mà bình phương không vượt quá số đó.")],
             [S("Ước và bội", (mkn(m_uoc, "uoc"), 20)),
              S("Số nguyên tố", (mkn(m_snt, "snt"), 20)),
              S("Phân tích ra thừa số nguyên tố", (mkn(m_ptich, "ptich"), 20)),
              S("Luyện tập", (mkn(m_uoc, "uoc"), 10), (mkn(m_snt, "snt"), 10)),
              S("Luyện tập chung", (mkn(m_ptich, "ptich"), 10), (mkn(m_snt, "snt"), 5), (mkn(m_uoc, "uoc"), 5))])


# ------------------------------------------------------------ 5. ƯCLN, BCNN
def m_ucln():
    g = ri(2, 15)
    a, b = g * ri(2, 12), g * ri(2, 12)
    if a == b or math.gcd(a, b) != g:
        return None
    return M("Tìm ƯCLN(%d, %d)." % (a, b), num(g), [num(g * 2) if a % (g * 2) == 0 and b % (g * 2) == 0 else num(min(a, b)), num(a * b // g), num(g // 2) if g > 3 and g % 2 == 0 else num(g + 1), num(1)],
             "%d = %s; %d = %s. Lấy thừa số chung với số mũ nhỏ nhất: ƯCLN = %d." % (a, fac_s(factor(a)), b, fac_s(factor(b)), g))


def m_bcnn():
    a, b = ri(4, 30), ri(4, 30)
    if a == b or a % b == 0 or b % a == 0:
        return None
    l = a * b // math.gcd(a, b)
    return M("Tìm BCNN(%d, %d)." % (a, b), num(l), [num(a * b) if a * b != l else num(l * 2), num(math.gcd(a, b)), num(l // 2) if l % 2 == 0 and (l // 2) % a == 0 else num(l + a), num(max(a, b))],
             "%d = %s; %d = %s. Lấy mọi thừa số với số mũ lớn nhất: BCNN = %d." % (a, fac_s(factor(a)), b, fac_s(factor(b)), l))


def m_ucln_bai():
    g = ri(3, 18)
    a, b = g * ri(2, 9), g * ri(2, 9)
    if math.gcd(a, b) != g or a == b:
        return None
    t = ch([("Có %d quyển vở và %d bút chì. Cô giáo muốn chia đều vào các phần quà sao cho số vở, số bút ở mỗi phần như nhau. Có thể chia được nhiều nhất bao nhiêu phần quà?", "phần quà"),
            ("Một mảnh vườn hình chữ nhật dài %d m, rộng %d m được chia thành các ô vuông bằng nhau, cạnh là số tự nhiên (m), không thừa. Cạnh ô vuông lớn nhất là bao nhiêu mét?", "m"),
            ("Lớp có %d bạn nam và %d bạn nữ được chia thành các nhóm, số nam ở các nhóm bằng nhau, số nữ cũng vậy. Chia được nhiều nhất bao nhiêu nhóm?", "nhóm")])
    q, u_ = t
    return M(q % (a, b), "%d %s" % (g, u_), ["%d %s" % (x, u_) for x in (a * b // g, min(a, b), g // 2 if g % 2 == 0 and g > 2 else g + 1, 1) if x != g],
             "Số cần tìm là ƯCLN(%d, %d) = %d." % (a, b, g))


def m_bcnn_bai():
    a, b, c = R_sample([4, 5, 6, 8, 9, 10, 12, 15, 18], 3)
    l = a * b // math.gcd(a, b)
    l = l * c // math.gcd(l, c)
    if l > 200:
        return None
    lo = ri(1, 4) * l - ri(1, l - 1)
    hi = lo + l - 1
    n = (lo // l + 1) * l if lo % l else lo
    if not lo <= n <= hi or lo < 50:
        return None
    return M("Số học sinh của một trường khi xếp hàng %d, hàng %d, hàng %d đều vừa đủ. Biết số học sinh trong khoảng từ %d đến %d. Tính số học sinh." % (a, b, c, lo, hi),
             "%d học sinh" % n, ["%d học sinh" % x for x in (n - l if n - l > 0 else n + 2 * l, n + l, a * b * c, n + 1) if x != n],
             "Số học sinh là bội chung của %d, %d, %d. BCNN = %d, bội trong khoảng %d–%d là %d." % (a, b, c, l, lo, hi, n))


def u5():
    return U("uoc-chung-lon-nhat-boi-chung-nho-nhat", "S",
             "Xác định ước chung, ước chung lớn nhất, bội chung, bội chung nhỏ nhất của hai hoặc ba số; vận dụng giải bài toán thực tế.",
             "Ước chung lớn nhất. Bội chung nhỏ nhất", "ƯCLN và BCNN",
             "Phiếu bài tập Toán 6: tìm ƯCLN, BCNN bằng phân tích ra thừa số nguyên tố, bài toán chia nhóm, xếp hàng. 100 câu có đáp án.",
             "ƯCLN: thừa số chung, số mũ nhỏ nhất", "BCNN: thừa số chung và riêng, số mũ lớn nhất.",
             ["Phân tích mỗi số ra thừa số nguyên tố.",
              "ƯCLN: chọn các thừa số chung, mỗi thừa số lấy số mũ nhỏ nhất rồi nhân lại.",
              "BCNN: chọn các thừa số chung và riêng, mỗi thừa số lấy số mũ lớn nhất rồi nhân lại."],
             [("ƯCLN(24, 36).", ["24 = 2³ · 3; 36 = 2² · 3².", "2² · 3 = 12."], "12."),
              ("BCNN(12, 18).", ["12 = 2² · 3; 18 = 2 · 3².", "2² · 3² = 36."], "36.")],
             [("Lấy số mũ lớn nhất khi tìm ƯCLN", "ƯCLN lấy số mũ nhỏ nhất, BCNN mới lấy số mũ lớn nhất."),
              ("Cho BCNN(a, b) = a · b", "Chỉ đúng khi a và b nguyên tố cùng nhau.")],
             [("Hai số nguyên tố cùng nhau là gì?", "Là hai số có ƯCLN bằng 1, ví dụ 8 và 15."),
              ("Bài toán nào dùng ƯCLN, bài nào dùng BCNN?", "Chia đều «nhiều nhất» dùng ƯCLN; xếp hàng «vừa đủ», gặp lại nhau dùng BCNN.")],
             [S("ƯCLN", (mkn(m_ucln, "ucln"), 20)),
              S("BCNN", (mkn(m_bcnn, "bcnn"), 20)),
              S("Luyện tập", (mkn(m_ucln, "ucln"), 10), (mkn(m_bcnn, "bcnn"), 10)),
              S("Bài toán ƯCLN", (mkn(m_ucln_bai, "ucln_bai"), 20)),
              S("Bài toán BCNN", (mkn(m_bcnn_bai, "bcnn_bai"), 20))])


# ------------------------------------------------------------ 6–7. Số nguyên
def m_so_nguyen():
    k = ri(0, 3)
    if k == 0:
        a = ri(-99, 99)
        if a == 0:
            return None
        return M("Số đối của %s là" % sn(a), sn(-a), [sn(a), sn(abs(a) + 1), "0", sn(-a + 1)], "Số đối của a là −a; số đối của %s là %s." % (sn(a), sn(-a)))
    if k == 1:
        xs = R_sample(range(-30, 31), 4)
        up = ri(0, 1)
        r = sorted(xs) if up else sorted(xs, reverse=True)
        J = lambda ys: "; ".join(sn(y) for y in ys)
        w = sorted(xs, key=abs)
        return M("Sắp xếp các số %s theo thứ tự %s." % (J(xs), "tăng dần" if up else "giảm dần"), J(r), [J(r[::-1]), J(w if up else w[::-1]), J([r[1], r[0], r[2], r[3]])],
                 "Số âm nhỏ hơn 0, số âm có phần số lớn hơn thì nhỏ hơn: %s." % J(r))
    if k == 2:
        a, b = ri(-50, 50), ri(-50, 50)
        if a == b:
            return None
        sg = "&lt;" if a < b else "&gt;"
        return M("Điền dấu thích hợp: %s … %s" % (sn(a), sn(b)), sg, ["&gt;" if sg == "&lt;" else "&lt;", "=", "≥" if sg == "&lt;" else "≤"],
                 "Trên trục số, số bên trái nhỏ hơn số bên phải.")
    t = ri(-15, 15)
    d = ri(2, 12)
    if t == 0:
        return None
    up = ri(0, 1)
    nt = t + d if up else t - d
    return M("Nhiệt độ buổi sáng là %s °C, đến trưa nhiệt độ %s %d °C. Nhiệt độ buổi trưa là" % (sn(t), "tăng" if up else "giảm", d), "%s °C" % sn(nt),
             ["%s °C" % sn(x) for x in (t - d if up else t + d, -nt, nt + 1) if x != nt], "%s %s %d = %s." % (sn(t), "+" if up else MINUS, d, sn(nt)))


def m_pt_nguyen():
    a, b = ri(-60, 60), ri(-60, 60)
    if a == 0 or b == 0:
        return None
    k = ri(0, 3)
    if k == 0:
        v = a + b
        return M("Tính: %s + %s" % (sn(a), par(b)), sn(v), [sn(a - b), sn(-v) if v else sn(abs(a) + abs(b)), sn(abs(a) + abs(b)) if abs(a) + abs(b) != v else sn(v + 1)],
                 "Cộng hai số %s." % ("cùng dấu: cộng phần số tự nhiên, giữ dấu chung" if a * b > 0 else "khác dấu: lấy hiệu phần số tự nhiên, dấu của số có phần số lớn hơn"))
    if k == 1:
        v = a - b
        return M("Tính: %s − %s" % (sn(a), par(b)), sn(v), [sn(a + b), sn(-v) if v else sn(1), sn(b - a + 2) if b - a + 2 != v else sn(v + 2)],
                 "Trừ một số là cộng với số đối: %s + %s = %s." % (sn(a), par(-b), sn(v)))
    a, b = ri(-15, 15), ri(-15, 15)
    if a == 0 or b == 0 or abs(a) == 1 or abs(b) == 1:
        return None
    if k == 2:
        v = a * b
        return M("Tính: %s · %s" % (sn(a), par(b)), sn(v), [sn(-v), sn(a + b), sn(v + a)],
                 "Hai số %s dấu nhân với nhau được số %s." % ("cùng" if a * b > 0 else "khác", "dương" if v > 0 else "âm"))
    v = a * b
    return M("Tính: %s : %s" % (sn(v), par(b)), sn(a), [sn(-a), sn(v - b), sn(b)] if b != a and b != -a else [sn(-a), sn(v - b), sn(a + 1)],
             "Chia hai số nguyên: chia phần số tự nhiên, cùng dấu được số dương, khác dấu được số âm.")


def m_ngoac():
    a, b, c = ri(-40, 40), ri(-40, 40), ri(-40, 40)
    if 0 in (a, b, c):
        return None
    k = ri(0, 1)
    if k == 0:
        v = a - (b - c)
        return M("Tính: %s − (%s − %s)" % (sn(a), sn(b), par(c)), sn(v), [sn(a - b - c), sn(a + b - c), sn(v + 2)],
                 "Bỏ ngoặc có dấu «−» đằng trước thì đổi dấu mọi số hạng trong ngoặc: %s − %s + %s = %s." % (sn(a), par(b), par(c), sn(v)))
    v = a * (b + c)
    return M("Tính: %s · (%s + %s)" % (sn(a), sn(b), par(c)), sn(v), [sn(a * b + c), sn(-v), sn(a * b - a * c)],
             "%s · %s = %s." % (sn(a), par(b + c), sn(v)))


def m_nguyen_bai():
    k = ri(0, 2)
    if k == 0:
        h, d = ri(100, 900), ri(10, 80)
        return M("Một máy bay bay ở độ cao %s m, một tàu ngầm ở độ sâu %d m dưới mực nước biển. Độ cao của máy bay hơn độ cao của tàu ngầm bao nhiêu mét?" % (num(h), d),
                 "%s m" % num(h + d), ["%s m" % num(x) for x in (h - d, h, h + 2 * d)], "%s − (−%d) = %s (m)." % (num(h), d, num(h + d)))
    if k == 1:
        a, b = ri(1, 30) * 10000, ri(1, 30) * 10000
        v = a - b
        if v == 0:
            return None
        return M("Một cửa hàng tháng này thu được %s đồng nhưng phải chi %s đồng. Kết quả kinh doanh của cửa hàng được biểu diễn bằng số nguyên nào (đồng)?" % (num(a), num(b)),
                 sn(v), [sn(-v), sn(a + b), sn(v // 10)], "Lãi biểu diễn bằng số dương, lỗ bằng số âm: %s − %s = %s." % (num(a), num(b), sn(v)))
    t1, t2 = ri(-20, 5), ri(-30, -1)
    return M("Nhiệt độ ở Sa Pa là %s °C, ở một thành phố khác là %s °C. Nhiệt độ ở hai nơi chênh lệch bao nhiêu độ?" % (sn(t1), sn(t2)), "%d °C" % abs(t1 - t2),
             ["%d °C" % x for x in (abs(t1 + t2), abs(t1) + abs(t2) + 1, abs(t1 - t2) + 2) if x != abs(t1 - t2)], "Chênh lệch: %s − %s = %d (°C)." % (sn(max(t1, t2)), par(min(t1, t2)), abs(t1 - t2))) if t1 != t2 else None


def u6():
    return U("so-nguyen", "S",
             "Nhận biết số nguyên âm, tập hợp các số nguyên; biểu diễn số nguyên trên trục số; số đối; so sánh hai số nguyên; ý nghĩa của số nguyên âm trong thực tiễn.",
             "Tập hợp các số nguyên. So sánh số nguyên", "Số nguyên",
             "Phiếu bài tập Toán 6: số nguyên âm, số đối, so sánh và sắp xếp số nguyên, nhiệt độ, độ cao dưới mực nước biển. 100 câu có đáp án.",
             "ℤ = {…; −2; −1; 0; 1; 2; …}", "Trên trục số nằm ngang, số bên trái nhỏ hơn số bên phải.",
             ["Số nguyên âm dùng cho nhiệt độ dưới 0 °C, độ cao dưới mực nước biển, số tiền lỗ…",
              "Số đối của a là −a; hai số đối nhau cách đều điểm 0.",
              "Mọi số nguyên âm đều nhỏ hơn 0; trong hai số âm, số nào có phần số tự nhiên lớn hơn thì nhỏ hơn."],
             [("So sánh −7 và −3.", ["7 &gt; 3 nên −7 &lt; −3."], "−7 &lt; −3."),
              ("Số đối của −12.", ["Đổi dấu."], "12.")],
             [("Cho −7 &gt; −3 vì 7 &gt; 3", "Với số âm thì ngược lại: −7 &lt; −3."),
              ("Cho 0 là số nguyên dương", "0 không phải số dương cũng không phải số âm.")],
             [("Số nguyên âm có ở đâu trong cuộc sống?", "Nhiệt độ dưới 0 °C, độ sâu dưới mực nước biển, số tiền nợ…"),
              ("Hai số đối nhau có tổng bằng bao nhiêu?", "Bằng 0.")],
             [S("Số đối, so sánh", (mkn(m_so_nguyen, "so_nguyen"), 20)),
              S("Luyện tập", (mkn(m_so_nguyen, "so_nguyen"), 20)),
              S("Cộng, trừ số nguyên", (mkn(m_pt_nguyen, "pt_nguyen"), 20)),
              S("Bài toán thực tế", (mkn(m_nguyen_bai, "nguyen_bai"), 20)),
              S("Luyện tập chung", (mkn(m_so_nguyen, "so_nguyen"), 10), (mkn(m_pt_nguyen, "pt_nguyen"), 10))])


def u7():
    return U("phep-tinh-voi-so-nguyen", "S",
             "Thực hiện các phép cộng, trừ, nhân, chia (chia hết) trong tập hợp số nguyên; quy tắc dấu ngoặc; tính chất phép tính; bội và ước của số nguyên; giải bài toán thực tế.",
             "Phép cộng, trừ, nhân, chia số nguyên", "Phép tính với số nguyên",
             "Phiếu bài tập Toán 6: cộng, trừ, nhân, chia số nguyên, quy tắc dấu ngoặc, quy tắc dấu, bài toán thực tế. 100 câu có đáp án.",
             "Trừ một số là cộng với số đối của nó", "Nhân, chia: cùng dấu được số dương, khác dấu được số âm.",
             ["a − b = a + (−b).",
              "Bỏ ngoặc có dấu «−» đằng trước: đổi dấu tất cả các số hạng trong ngoặc.",
              "Tích (thương) hai số cùng dấu là số dương, khác dấu là số âm."],
             [("(−8) + 5", ["Khác dấu: 8 − 5 = 3, lấy dấu «−»."], "−3."),
              ("(−6) · (−4)", ["Cùng dấu nên dương."], "24.")],
             [("5 − (−3) = 2", "Trừ số âm là cộng số dương: 5 + 3 = 8."),
              ("Bỏ ngoặc 7 − (2 − 5) = 7 − 2 − 5", "Phải đổi dấu: 7 − 2 + 5 = 10.")],
             [("(−1) nhân với một số được gì?", "Được số đối của số đó."),
              ("Bội của −6 có phải bội của 6 không?", "Có, a là bội của b khi và chỉ khi a là bội của −b.")],
             [S("Cộng, trừ số nguyên", (mkn(m_pt_nguyen, "pt_nguyen"), 20)),
              S("Quy tắc dấu ngoặc", (mkn(m_ngoac, "ngoac"), 20)),
              S("Nhân, chia số nguyên", (mkn(m_pt_nguyen, "pt_nguyen"), 20)),
              S("Bài toán thực tế", (mkn(m_nguyen_bai, "nguyen_bai"), 20)),
              S("Luyện tập chung", (mkn(m_ngoac, "ngoac"), 10), (mkn(m_pt_nguyen, "pt_nguyen"), 10))])


# ------------------------------------------------------------ 8. Hình phẳng trong thực tiễn
def m_dt_hinh():
    k = ri(0, 5)
    a, b = ri(3, 30), ri(2, 20)
    if k == 0:
        if a <= b:
            return None
        return M("Hình chữ nhật có chiều dài %d cm, chiều rộng %d cm. Tính diện tích." % (a, b), "%s cm²" % num(a * b), ["%s cm²" % num(2 * (a + b)), "%s cm" % num(a * b), "%s cm²" % num(a + b)],
                 "S = %d · %d = %s (cm²)." % (a, b, num(a * b)))
    if k == 1:
        return M("Hình vuông có cạnh %d m. Tính chu vi." % a, "%s m" % num(4 * a), ["%s m" % num(a * a), "%s m" % num(2 * a), "%s m²" % num(4 * a)], "C = 4 · %d = %s (m)." % (a, num(4 * a)))
    if k == 2:
        if (a * b) % 2:
            return None
        return M("Hình thoi có hai đường chéo dài %d cm và %d cm. Tính diện tích." % (a, b), "%s cm²" % num(a * b // 2), ["%s cm²" % num(a * b), "%s cm²" % num(2 * (a + b)), "%s cm²" % num(a + b)],
                 "S = %d · %d : 2 = %s (cm²)." % (a, b, num(a * b // 2)))
    if k == 3:
        return M("Hình bình hành có độ dài một cạnh %d cm, chiều cao tương ứng %d cm. Tính diện tích." % (a, b), "%s cm²" % num(a * b), ["%s cm²" % num(a * b // 2) if (a * b) % 2 == 0 else "%s cm²" % num(a * b + 1), "%s cm²" % num(2 * (a + b)), "%s cm" % num(a * b)],
                 "S = cạnh đáy · chiều cao = %d · %d = %s (cm²)." % (a, b, num(a * b)))
    if k == 4:
        c, h = ri(2, 20), ri(2, 15)
        if a <= c or ((a + c) * h) % 2:
            return None
        return M("Hình thang cân có hai đáy %d m và %d m, chiều cao %d m. Tính diện tích." % (a, c, h), "%s m²" % num((a + c) * h // 2), ["%s m²" % num((a + c) * h), "%s m²" % num(a * c * h // 2) if (a * c * h) % 2 == 0 else "%s m²" % num(a * c), "%s m²" % num(a + c + h)],
                 "S = (%d + %d) · %d : 2 = %s (m²)." % (a, c, h, num((a + c) * h // 2)))
    return M("Hình lục giác đều có cạnh %d cm. Tính chu vi." % b, "%s cm" % num(6 * b), ["%s cm" % num(5 * b), "%s cm" % num(4 * b), "%s cm" % num(8 * b)], "Lục giác đều có 6 cạnh bằng nhau: 6 · %d = %s (cm)." % (b, num(6 * b)))


HINH6 = [("Hình nào có 3 cạnh bằng nhau và 3 góc bằng nhau?", "Tam giác đều", ["Hình vuông", "Hình chữ nhật", "Hình thoi"], "Tam giác đều có 3 cạnh bằng nhau, 3 góc bằng nhau (bằng 60°)."),
         ("Hình nào có 4 cạnh bằng nhau và 4 góc vuông?", "Hình vuông", ["Hình thoi", "Hình chữ nhật", "Hình bình hành"], "Hình vuông có 4 cạnh bằng nhau và 4 góc vuông."),
         ("Hình nào có 4 cạnh bằng nhau nhưng các góc không nhất thiết vuông?", "Hình thoi", ["Hình vuông", "Hình chữ nhật", "Hình thang cân"], "Hình thoi có 4 cạnh bằng nhau."),
         ("Lục giác đều có mấy cạnh bằng nhau?", "6", ["5", "8", "4"], "Lục giác đều có 6 cạnh bằng nhau."),
         ("Hai đường chéo của hình chữ nhật có đặc điểm gì?", "Bằng nhau và cắt nhau tại trung điểm mỗi đường", ["Vuông góc với nhau", "Không bằng nhau", "Song song với nhau"], "Hình chữ nhật có hai đường chéo bằng nhau."),
         ("Hai đường chéo của hình thoi có đặc điểm gì?", "Vuông góc với nhau", ["Bằng nhau", "Song song với nhau", "Không cắt nhau"], "Hai đường chéo của hình thoi vuông góc với nhau."),
         ("Hình bình hành có đặc điểm nào?", "Các cạnh đối song song và bằng nhau", ["Bốn cạnh bằng nhau", "Bốn góc vuông", "Hai đường chéo bằng nhau"], "Hình bình hành có các cạnh đối song song và bằng nhau."),
         ("Hình thang cân có đặc điểm nào?", "Hai cạnh bên bằng nhau, hai đường chéo bằng nhau", ["Bốn cạnh bằng nhau", "Hai đáy bằng nhau", "Bốn góc vuông"], "Hình thang cân có hai cạnh bên bằng nhau và hai đường chéo bằng nhau."),
         ("Lục giác đều được ghép từ mấy tam giác đều bằng nhau?", "6", ["4", "3", "8"], "Nối tâm với 6 đỉnh được 6 tam giác đều."),
         ("Mỗi góc của tam giác đều bằng bao nhiêu độ?", "60°", ["90°", "45°", "120°"], "180° : 3 = 60°.")]


def m_ghep():
    a, b, c = ri(4, 20), ri(3, 15), ri(2, 10)
    if c >= b or a <= c:
        return None
    S_ = a * b - c * c
    return M("Một mảnh vườn hình chữ nhật dài %d m, rộng %d m. Người ta làm một bể nước hình vuông cạnh %d m ở góc vườn. Tính diện tích phần đất còn lại." % (a, b, c),
             "%s m²" % num(S_), ["%s m²" % num(x) for x in (a * b + c * c, a * b - 4 * c, a * b) if x != S_], "%d · %d − %d · %d = %s (m²)." % (a, b, c, c, num(S_)))


def u8():
    return U("hinh-phang-trong-thuc-tien", "H",
             "Nhận dạng tam giác đều, hình vuông, lục giác đều, hình chữ nhật, hình thoi, hình bình hành, hình thang cân; tính chu vi và diện tích các hình trong thực tiễn.",
             "Một số hình phẳng trong thực tiễn", "Hình phẳng: chu vi, diện tích",
             "Phiếu bài tập Toán 6: tam giác đều, hình vuông, lục giác đều, hình chữ nhật, hình thoi, hình bình hành, hình thang cân, chu vi và diện tích. 100 câu có đáp án.",
             "S hình thoi = tích hai đường chéo : 2", "S bình hành = đáy × chiều cao; S thang = (a + b) × h : 2.",
             ["Nhận dạng hình qua cạnh, góc và đường chéo.",
              "Chu vi là tổng độ dài các cạnh; diện tích dùng đơn vị vuông (cm², m²).",
              "Hình ghép: chia thành các hình quen thuộc rồi cộng (hoặc trừ) diện tích."],
             [("Hình thoi có đường chéo 6 cm và 8 cm.", ["6 · 8 : 2 = 24."], "24 cm²."),
              ("Hình bình hành đáy 10 cm, cao 4 cm.", ["10 · 4 = 40."], "40 cm².")],
             [("Diện tích hình thoi = d₁ · d₂", "Phải chia 2."),
              ("Lấy cạnh bên làm chiều cao hình bình hành", "Chiều cao vuông góc với cạnh đáy.")],
             [("Vì sao tổ ong có hình lục giác đều?", "Lục giác đều ghép kín mặt phẳng và tiết kiệm vật liệu."),
              ("Hình vuông có phải hình thoi không?", "Có, hình vuông là hình thoi có góc vuông.")],
             [S("Nhận dạng hình", (mkn(bank(HINH6), "hinh6"), 10), (mkn(m_dt_hinh, "dt_hinh"), 10)),
              S("Chu vi, diện tích", (mkn(m_dt_hinh, "dt_hinh"), 20)),
              S("Luyện tập", (mkn(m_dt_hinh, "dt_hinh"), 20)),
              S("Hình ghép", (mkn(m_ghep, "ghep"), 20)),
              S("Luyện tập chung", (mkn(m_dt_hinh, "dt_hinh"), 14), (mkn(m_ghep, "ghep"), 6))])


# ------------------------------------------------------------ 9. Tính đối xứng
SHAPES = {"tam giác đều": (3, False), "hình vuông": (4, True), "hình chữ nhật": (2, True), "hình thoi": (2, True), "hình bình hành": (0, True),
          "hình thang cân": (1, False), "lục giác đều": (6, True), "hình tròn": (None, True), "tam giác cân (không đều)": (1, False), "ngũ giác đều": (5, False)}
LET_AX = {"A": 1, "B": 1, "C": 1, "D": 1, "E": 1, "H": 2, "I": 2, "M": 1, "O": 2, "T": 1, "U": 1, "V": 1, "W": 1, "X": 2, "Y": 1,
          "F": 0, "G": 0, "J": 0, "K": 1, "L": 0, "N": 0, "P": 0, "Q": 0, "R": 0, "S": 0, "Z": 0}
LET_C = {"H", "I", "N", "O", "S", "X", "Z"}


def m_doi_xung():
    k = ri(0, 3)
    if k == 0:
        s = ch([x for x in SHAPES if SHAPES[x][0] is not None])
        n = SHAPES[s][0]
        return M("%s có bao nhiêu trục đối xứng?" % cap(s), num(n), [num(x) for x in (n + 1, n - 1, n + 2, 2 * n) if x >= 0], "%s có %d trục đối xứng." % (cap(s), n))
    if k == 1:
        good = [x for x in SHAPES if SHAPES[x][1]]
        bad = [x for x in SHAPES if not SHAPES[x][1]]
        g = ch(good)
        bs = R_sample(bad, 3)
        allx = R_sample([g] + bs, 4)
        return M("Trong các hình: %s, hình nào có tâm đối xứng?" % ", ".join(allx), cap(g), [cap(x) for x in bs], "%s có tâm đối xứng là giao điểm của các đường chéo (hoặc tâm của hình)." % cap(g))
    if k == 2:
        g = ch(sorted(LET_C))
        bs = R_sample([x for x in LET_AX if x not in LET_C], 3)
        allx = R_sample([g] + bs, 4)
        return M("Trong các chữ cái in hoa %s, chữ nào có tâm đối xứng?" % ", ".join(allx), g, bs, "Quay chữ %s nửa vòng quanh tâm, ta được chính nó." % g)
    g = ch([x for x in LET_AX if LET_AX[x] >= 1])
    bs = R_sample([x for x in LET_AX if LET_AX[x] == 0], 3)
    allx = R_sample([g] + bs, 4)
    return M("Trong các chữ cái in hoa %s, chữ nào có trục đối xứng?" % ", ".join(allx), g, bs, "Gấp chữ %s theo một đường thẳng, hai nửa trùng khít nhau." % g)


def u9():
    return U("hinh-co-truc-doi-xung-tam-doi-xung", "H",
             "Nhận biết trục đối xứng, tâm đối xứng của một hình phẳng; nhận biết hình có trục đối xứng, hình có tâm đối xứng trong tự nhiên, nghệ thuật, kiến trúc.",
             "Hình có trục đối xứng, hình có tâm đối xứng", "Tính đối xứng",
             "Phiếu bài tập Toán 6: hình có trục đối xứng, số trục đối xứng, hình có tâm đối xứng, chữ cái đối xứng. 100 câu có đáp án.",
             "Trục đối xứng: gấp hình, hai nửa trùng khít", "Tâm đối xứng: quay nửa vòng quanh tâm, hình trùng với chính nó.",
             ["Hình có trục đối xứng: gấp theo trục, hai nửa trùng khít nhau.",
              "Hình có tâm đối xứng: quay 180° quanh tâm, hình trùng với chính nó.",
              "Hình vuông có 4 trục, hình chữ nhật có 2 trục, tam giác đều có 3 trục; hình bình hành không có trục đối xứng nhưng có tâm đối xứng."],
             [("Hình chữ nhật có mấy trục đối xứng?", ["Hai đường nối trung điểm các cạnh đối."], "2 trục."),
              ("Chữ N có tâm đối xứng không?", ["Quay nửa vòng, chữ N vẫn là chữ N."], "Có.")],
             [("Cho đường chéo hình chữ nhật là trục đối xứng", "Gấp theo đường chéo, hai nửa không trùng khít."),
              ("Cho hình bình hành có trục đối xứng", "Hình bình hành chỉ có tâm đối xứng.")],
             [("Hình tròn có bao nhiêu trục đối xứng?", "Vô số: mọi đường thẳng đi qua tâm."),
              ("Tìm hình đối xứng ở đâu?", "Lá cây, con bướm, bông hoa, mái đình, hoa văn trống đồng…")],
             [S("Trục đối xứng", (mkn(m_doi_xung, "doi_xung"), 20)),
              S("Tâm đối xứng", (mkn(m_doi_xung, "doi_xung"), 20)),
              S("Chữ cái đối xứng", (mkn(m_doi_xung, "doi_xung"), 20)),
              S("Luyện tập", (mkn(m_doi_xung, "doi_xung"), 20)),
              S("Luyện tập chung", (mkn(m_doi_xung, "doi_xung"), 20))])


# ------------------------------------------------------------ 10–11. Phân số
def rfr(lo=-12, hi=12, dmax=12):
    b = ri(2, dmax)
    a = ri(lo, hi)
    if a == 0:
        return None
    return Fr(a, b)


def m_ps_bang():
    a, b = ri(-9, 9), ri(2, 9)
    if a == 0 or math.gcd(abs(a), b) != 1:
        return None
    k = ri(2, 6)
    if ri(0, 1):
        return M("Tìm x, biết %s = %s" % (fq_raw(a, b), fq_raw_x("x", b * k)), sn(a * k), [sn(a + k), sn(a * k + 1), sn(-a * k)],
                 "Nhân cả tử và mẫu của %s với %d: x = %s." % (fq_raw(a, b), k, sn(a * k)))
    n, d = a * k, b * k
    return M("Rút gọn phân số %s về phân số tối giản." % fq_raw(n, d), fq(Fr(a, b)), [fq_raw(n // 2, d // 2) if n % 2 == 0 and d % 2 == 0 and k % 2 == 0 and k != 2 else fq_raw(a, b + 1), fq_raw(-a, b), fq_raw(b, a) if abs(a) > 1 else fq_raw(a * 2, b)],
             "Chia cả tử và mẫu cho ƯCLN(%d, %d) = %d." % (abs(n), d, k))


def fq_raw(a, b):
    """分母を正にした、約分しない分数"""
    return (MINUS if a < 0 else "") + "<span class='fr'><span class='fn'>%d</span><span class='fd'>%d</span></span>" % (abs(a), b)


def fq_raw_x(x, b):
    return "<span class='fr'><span class='fn'>%s</span><span class='fd'>%d</span></span>" % (x, b)


def m_ps_ss():
    f, g = rfr(), rfr()
    if f is None or g is None or f == g:
        return None
    sg = "&lt;" if f < g else "&gt;"
    return M("So sánh: %s … %s" % (fq(f), fq(g)), sg, ["&gt;" if sg == "&lt;" else "&lt;", "=", "≥" if sg == "&lt;" else "≤"],
             "Quy đồng mẫu số (mẫu dương) rồi so sánh tử số: %s %s %s." % (fq(f), sg, fq(g)))


def m_ps_tinh():
    f, g = rfr(-9, 9, 10), rfr(-9, 9, 10)
    if f is None or g is None:
        return None
    op = ch("+−·:")
    if op == ":" and g == 0:
        return None
    v = {"+": f + g, "−": f - g, "·": f * g, ":": f / g}[op]
    w = {"+": [Fr(f.numerator + g.numerator, f.denominator + g.denominator), f - g, -v],
         "−": [Fr(f.numerator - g.numerator, f.denominator - g.denominator) if f.denominator != g.denominator else f + g, f + g, -v],
         "·": [f / g, Fr(f.numerator * g.numerator, f.denominator), -v],
         ":": [f * g, 1 / v, -v]}[op]
    return M("Tính: %s %s %s" % (fq(f), op, par(fq(g))), fq(v), [fq(x) for x in w if x != v],
             {"+": "Quy đồng mẫu số rồi cộng các tử số.", "−": "Quy đồng mẫu số rồi trừ các tử số.", "·": "Nhân tử với tử, mẫu với mẫu rồi rút gọn.", ":": "Nhân với phân số nghịch đảo của số chia."}[op] + " Kết quả %s." % fq(v))


def m_ps_bai():
    k = ri(0, 1)
    a, b = ri(1, 7), ri(2, 9)
    if a >= b:
        return None
    n = b * ri(3, 30)
    if k == 0:
        t = ch(["Lớp 6A có %d học sinh, trong đó %s số học sinh thích bóng đá. Có bao nhiêu học sinh thích bóng đá?",
                "Một quãng đường dài %d km, ô tô đã đi được %s quãng đường. Ô tô đã đi được bao nhiêu ki-lô-mét?"])
        u_ = "học sinh" if "học sinh" in t else "km"
        return M(t % (n, fq(Fr(a, b))), "%d %s" % (n * a // b, u_), ["%d %s" % (x, u_) for x in (n // b, n - n * a // b, n * b // a if n * b % a == 0 else n + a)],
                 "Tìm %s của %d: %d · %s = %d." % (fq(Fr(a, b)), n, n, fq(Fr(a, b)), n * a // b))
    m = n * a // b
    return M("%s số tiền tiết kiệm của An là %s đồng. Hỏi An tiết kiệm được bao nhiêu tiền?" % (cap_fr(a, b), num(m * 1000)), dong(n * 1000),
             [dong(x * 1000) for x in (m * a // b if (m * a) % b == 0 else m + 1, m, n + m)], "Tìm một số biết %s của nó là %s: %s : %s = %s." % (fq(Fr(a, b)), num(m * 1000), num(m * 1000), fq(Fr(a, b)), num(n * 1000)))


def cap_fr(a, b):
    return fq(Fr(a, b))


def u10():
    return U("phan-so", "S",
             "Nhận biết phân số với tử số hoặc mẫu số là số nguyên âm; hai phân số bằng nhau; tính chất cơ bản của phân số; rút gọn; so sánh hai phân số; hỗn số dương.",
             "Phân số. Tính chất cơ bản, so sánh phân số", "Phân số",
             "Phiếu bài tập Toán 6: phân số với tử, mẫu là số nguyên, hai phân số bằng nhau, rút gọn phân số, so sánh phân số. 100 câu có đáp án.",
             "Nhân (chia) cả tử và mẫu với cùng một số khác 0", "Phân số tối giản: tử và mẫu có ƯCLN bằng 1.",
             ["a/b = c/d khi a · d = b · c.",
              "Rút gọn: chia cả tử và mẫu cho ƯCLN của chúng.",
              "So sánh: đưa về cùng mẫu dương, phân số nào có tử lớn hơn thì lớn hơn."],
             [("Rút gọn 18/24.", ["ƯCLN(18, 24) = 6."], "3/4."),
              ("So sánh −3/4 và −2/3.", ["−9/12 và −8/12.", "−9 &lt; −8."], "−3/4 &lt; −2/3.")],
             [("So sánh tử số khi mẫu khác nhau", "Phải quy đồng mẫu số trước."),
              ("Cho −2/3 &lt; −3/4", "−8/12 &gt; −9/12 nên −2/3 &gt; −3/4.")],
             [("Phân số có mẫu âm viết thế nào?", "Nhân cả tử và mẫu với −1 để mẫu dương: 3/(−5) = −3/5."),
              ("Có cách so sánh nhanh không?", "Nếu cùng tử dương, phân số nào có mẫu nhỏ hơn thì lớn hơn.")],
             [S("Phân số bằng nhau, rút gọn", (mkn(m_ps_bang, "ps_bang"), 20)),
              S("So sánh phân số", (mkn(m_ps_ss, "ps_ss"), 20)),
              S("Luyện tập", (mkn(m_ps_bang, "ps_bang"), 10), (mkn(m_ps_ss, "ps_ss"), 10)),
              S("Luyện tập (tiếp)", (mkn(m_ps_ss, "ps_ss"), 10), (mkn(m_ps_bang, "ps_bang"), 10)),
              S("Luyện tập chung", (mkn(m_ps_bang, "ps_bang"), 10), (mkn(m_ps_ss, "ps_ss"), 10))])


def u11():
    return U("phep-tinh-voi-phan-so", "S",
             "Thực hiện các phép cộng, trừ, nhân, chia phân số; tính chất phép tính; tính giá trị phân số của một số; tìm một số biết giá trị phân số của số đó.",
             "Phép tính với phân số. Hai bài toán về phân số", "Phép tính với phân số",
             "Phiếu bài tập Toán 6: cộng, trừ, nhân, chia phân số, tìm giá trị phân số của một số, tìm một số biết giá trị phân số của nó. 100 câu có đáp án.",
             "a/b : c/d = a/b · d/c", "Giá trị m/n của b là b · m/n; biết m/n của số đó là a thì số đó là a : m/n.",
             ["Cộng, trừ: quy đồng mẫu rồi cộng, trừ tử số.",
              "Nhân: tử nhân tử, mẫu nhân mẫu; chia: nhân với số nghịch đảo.",
              "Rút gọn kết quả về phân số tối giản."],
             [("2/3 + (−1/4)", ["8/12 − 3/12."], "5/12."),
              ("3/4 : 9/8", ["3/4 · 8/9 = 24/36."], "2/3.")],
             [("Cộng tử với tử, mẫu với mẫu", "Phải quy đồng mẫu số trước khi cộng."),
              ("Chia phân số bằng cách chia tử cho tử", "Nhân với phân số nghịch đảo của số chia.")],
             [("Số nghịch đảo của −2/5 là gì?", "−5/2, vì (−2/5) · (−5/2) = 1."),
              ("Hai bài toán về phân số khác nhau thế nào?", "Biết số, tìm phần thì nhân; biết phần, tìm số thì chia.")],
             [S("Cộng, trừ phân số", (mkn(m_ps_tinh, "ps_tinh"), 20)),
              S("Nhân, chia phân số", (mkn(m_ps_tinh, "ps_tinh"), 20)),
              S("Luyện tập", (mkn(m_ps_tinh, "ps_tinh"), 20)),
              S("Hai bài toán về phân số", (mkn(m_ps_bai, "ps_bai"), 20)),
              S("Luyện tập chung", (mkn(m_ps_tinh, "ps_tinh"), 10), (mkn(m_ps_bai, "ps_bai"), 10))])


# ------------------------------------------------------------ 12. Số thập phân
def m_tp_tinh():
    a, b = Fr(ri(-999, 999), ch([10, 100])), Fr(ri(-999, 999), ch([10, 100]))
    if a == 0 or b == 0:
        return None
    op = ch("+−·")
    if op == "·":
        a, b = Fr(ri(-99, 99), 10), Fr(ri(-30, 30), 10)
        if a == 0 or b == 0:
            return None
    v = {"+": a + b, "−": a - b, "·": a * b}[op]
    w = {"+": [a - b, -v, v + 1], "−": [a + b, -v, v - 1], "·": [v * 10, -v, v / 10]}[op]
    return M("Tính: %s %s %s" % (dz(a), op, par(dz(b))), dz(v), [dz(x) for x in w if x != v],
             "Làm như với số nguyên, đặt dấu phẩy đúng chỗ. Kết quả %s." % dz(v))


def m_lam_tron6():
    x = Fr(ri(1000, 999999), 1000)
    p = ch([0, 1, 2])
    q = Fr(round(x * 10 ** p + Fr(1, 10 ** 9)), 10 ** p) if True else 0
    q = Fr(int(x * 10 ** p + Fr(1, 2)), 10 ** p)
    dn = Fr(int(x * 10 ** p), 10 ** p)
    if x == dn:
        return None
    names = {0: "hàng đơn vị", 1: "hàng phần mười", 2: "hàng phần trăm"}
    up = dn + Fr(1, 10 ** p)
    alt = up if q == dn else dn
    f = lambda y: format_dec(y, p)
    return M("Làm tròn số %s đến %s." % (dz(x), names[p]), f(q), [f(alt), f(q + Fr(1, 10 ** p)), f(q - Fr(1, 10 ** p)) if q - Fr(1, 10 ** p) != alt else f(q + 2 * Fr(1, 10 ** p))],
             "Xét chữ số ngay sau %s: từ 5 trở lên thì làm tròn lên." % names[p])


def format_dec(y, p):
    s = dz(y)
    if p == 0:
        return s
    if "," not in s:
        s += ","
    ip, fp = s.split(",")
    return ip + "," + fp.ljust(p, "0")


def m_pt_phan_tram():
    k = ri(0, 2)
    if k == 0:
        a, b = ri(1, 40), ch([20, 25, 40, 50, 80])
        if a >= b:
            return None
        p = Fr(a * 100, b)
        return M("Tỉ số phần trăm của %d và %d là" % (a, b), dz(p) + "%", [dz(Fr(b * 100, a)) + "%" if a else None, dz(Fr(a, b)) + "%", dz(p + 10) + "%"],
                 "%d : %d · 100%% = %s%%." % (a, b, dz(p)))
    if k == 1:
        p = ch([5, 10, 12, 15, 20, 25, 30, 40, 60, 75])
        n = ri(2, 50) * 20
        return M("Tính %d%% của %s." % (p, num(n)), dz(Fr(n * p, 100)), [dz(Fr(n * p, 10)), dz(Fr(n, p)), dz(Fr(n * (100 - p), 100))], "%s · %d : 100 = %s." % (num(n), p, dz(Fr(n * p, 100))))
    g = ri(10, 99) * 10000
    p = ch([10, 15, 20, 25, 30])
    return M("Một chiếc áo giá %s đồng được giảm giá %d%%. Giá chiếc áo sau khi giảm là" % (num(g), p), dong(g * (100 - p) // 100), [dong(g * p // 100), dong(g - p * 1000), dong(g * (100 + p) // 100)],
             "Giá mới = %s · (100%% − %d%%) = %s." % (num(g), p, dong(g * (100 - p) // 100)))


def u12():
    return U("so-thap-phan-ti-so-phan-tram", "S",
             "Nhận biết số thập phân âm; so sánh, thực hiện các phép tính với số thập phân; làm tròn và ước lượng; tỉ số và tỉ số phần trăm; giải bài toán về tỉ số phần trăm.",
             "Số thập phân. Tỉ số và tỉ số phần trăm", "Số thập phân, tỉ số phần trăm",
             "Phiếu bài tập Toán 6: số thập phân âm, cộng trừ nhân số thập phân, làm tròn, tỉ số phần trăm, giảm giá. 100 câu có đáp án.",
             "Tỉ số phần trăm của a và b: a : b · 100%", "Làm tròn: chữ số bỏ đi đầu tiên ≥ 5 thì làm tròn lên.",
             ["Tính với số thập phân âm như với số nguyên, chú ý dấu và dấu phẩy.",
              "Làm tròn đến hàng nào thì xét chữ số ngay sau hàng đó.",
              "a% của b bằng b · a : 100."],
             [("(−2,5) + 4,75", ["Khác dấu: 4,75 − 2,5 = 2,25."], "2,25."),
              ("15% của 200.", ["200 · 15 : 100 = 30."], "30.")],
             [("Làm tròn 3,45 đến hàng phần mười được 3,4", "Chữ số bỏ đi là 5 nên làm tròn lên: 3,5."),
              ("Tính 15% của 200 bằng 200 : 15", "Phải nhân: 200 · 15 : 100.")],
             [("Số thập phân âm dùng khi nào?", "Ví dụ nhiệt độ −2,5 °C hay mực nước giảm 0,75 m."),
              ("Giảm giá 20% còn lại bao nhiêu phần trăm?", "Còn 80% giá ban đầu.")],
             [S("Phép tính với số thập phân", (mkn(m_tp_tinh, "tp_tinh"), 20)),
              S("Làm tròn số thập phân", (mkn(m_lam_tron6, "lam_tron6"), 20)),
              S("Tỉ số phần trăm", (mkn(m_pt_phan_tram, "pt_phan_tram"), 20)),
              S("Luyện tập", (mkn(m_tp_tinh, "tp_tinh"), 10), (mkn(m_lam_tron6, "lam_tron6"), 10)),
              S("Luyện tập chung", (mkn(m_pt_phan_tram, "pt_phan_tram"), 10), (mkn(m_tp_tinh, "tp_tinh"), 10))])


# ------------------------------------------------------------ 13. Điểm, đường thẳng, đoạn thẳng
def m_doan():
    k = ri(0, 3)
    a = ri(2, 20)
    if k == 0:
        return M("M là trung điểm của đoạn thẳng AB, AB = %d cm. Độ dài đoạn AM là" % (2 * a), "%d cm" % a, ["%d cm" % x for x in (2 * a, a + 1, 4 * a)], "AM = AB : 2 = %d cm." % a)
    b = ri(2, 20)
    if k == 1:
        return M("Điểm C nằm giữa hai điểm A và B, AC = %d cm, CB = %d cm. Độ dài AB là" % (a, b), "%d cm" % (a + b), ["%d cm" % x for x in (abs(a - b), a * b, a + b + 1) if x != a + b], "AB = AC + CB = %d cm." % (a + b))
    if k == 2:
        if a <= b:
            a, b = b + ri(1, 5), a
        return M("Điểm M nằm giữa A và B, AB = %d cm, AM = %d cm. Độ dài MB là" % (a, b), "%d cm" % (a - b), ["%d cm" % x for x in (a + b, b, a - b + 1) if x != a - b], "MB = AB − AM = %d cm." % (a - b))
    n = ri(4, 12)
    if ri(0, 1):
        return M("Cho %d điểm, không có ba điểm nào thẳng hàng. Vẽ được bao nhiêu đường thẳng đi qua hai trong các điểm đó?" % n, num(n * (n - 1) // 2), [num(n * (n - 1)), num(n), num(n * (n - 1) // 2 + n)],
                 "Mỗi điểm nối với %d điểm còn lại, mỗi đường được đếm 2 lần: %d · %d : 2 = %d." % (n - 1, n, n - 1, n * (n - 1) // 2))
    return M("Trên một đường thẳng có %d điểm phân biệt. Có bao nhiêu đoạn thẳng có hai đầu mút là hai trong các điểm đó?" % n, num(n * (n - 1) // 2), [num(n - 1), num(n * (n - 1)), num(n)],
             "Số đoạn thẳng: %d · %d : 2 = %d." % (n, n - 1, n * (n - 1) // 2))


HINH13 = [("Qua hai điểm phân biệt có bao nhiêu đường thẳng?", "Một và chỉ một", ["Hai", "Vô số", "Không có"], "Có một và chỉ một đường thẳng đi qua hai điểm phân biệt."),
          ("Hai đường thẳng phân biệt có nhiều nhất bao nhiêu điểm chung?", "1", ["2", "0", "Vô số"], "Hai đường thẳng phân biệt hoặc cắt nhau (1 điểm chung) hoặc song song (0 điểm chung)."),
          ("Hai đường thẳng không có điểm chung gọi là gì?", "Hai đường thẳng song song", ["Hai đường thẳng cắt nhau", "Hai đường thẳng trùng nhau", "Hai tia đối nhau"], "Không có điểm chung: song song."),
          ("Ba điểm cùng thuộc một đường thẳng gọi là gì?", "Ba điểm thẳng hàng", ["Ba điểm song song", "Ba điểm đối xứng", "Ba điểm cắt nhau"], "Đó là ba điểm thẳng hàng."),
          ("Hình gồm điểm O và một phần đường thẳng bị chia ra bởi O gọi là gì?", "Tia gốc O", ["Đoạn thẳng", "Đường thẳng", "Góc"], "Đó là tia gốc O."),
          ("Hai tia chung gốc và tạo thành một đường thẳng gọi là gì?", "Hai tia đối nhau", ["Hai tia trùng nhau", "Hai tia song song", "Hai đoạn thẳng"], "Đó là hai tia đối nhau."),
          ("Trung điểm M của đoạn AB thỏa mãn điều gì?", "M nằm giữa A, B và MA = MB", ["MA = AB", "M nằm ngoài đoạn AB", "MA = 2MB"], "Trung điểm nằm giữa và cách đều hai đầu mút."),
          ("Đoạn thẳng AB là hình gồm những gì?", "Điểm A, điểm B và tất cả các điểm nằm giữa A và B", ["Chỉ hai điểm A và B", "Tất cả các điểm trên đường thẳng AB", "Các điểm nằm ngoài A và B"], "Định nghĩa đoạn thẳng AB.")]


def u13():
    return U("diem-duong-thang-tia-doan-thang", "H",
             "Nhận biết điểm, đường thẳng, ba điểm thẳng hàng, hai đường thẳng cắt nhau, song song; tia; đoạn thẳng, độ dài đoạn thẳng; trung điểm của đoạn thẳng.",
             "Điểm, đường thẳng, tia, đoạn thẳng, trung điểm", "Điểm, đường thẳng, đoạn thẳng",
             "Phiếu bài tập Toán 6: điểm và đường thẳng, ba điểm thẳng hàng, tia, đoạn thẳng, độ dài đoạn thẳng, trung điểm. 100 câu có đáp án.",
             "M là trung điểm AB: MA = MB = AB : 2", "C nằm giữa A và B thì AC + CB = AB.",
             ["Qua hai điểm phân biệt có một và chỉ một đường thẳng.",
              "Nếu C nằm giữa A và B thì AC + CB = AB.",
              "Trung điểm M của AB nằm giữa A, B và MA = MB = AB : 2."],
             [("C nằm giữa A, B; AC = 3 cm, CB = 5 cm.", ["AB = 3 + 5."], "8 cm."),
              ("M là trung điểm AB, AB = 10 cm.", ["AM = 10 : 2."], "5 cm.")],
             [("Đếm đường thẳng bằng n · (n − 1)", "Mỗi đường được đếm hai lần nên chia 2."),
              ("Cho tia AB và tia BA là một", "Hai tia khác gốc nên khác nhau.")],
             [("Đường thẳng có độ dài không?", "Không, đường thẳng không giới hạn về hai phía; chỉ đoạn thẳng có độ dài."),
              ("Có thể có hai trung điểm của một đoạn thẳng không?", "Không, mỗi đoạn thẳng có đúng một trung điểm.")],
             [S("Điểm, đường thẳng, tia", (mkn(bank(HINH13), "hinh13"), 6), (mkn(m_doan, "doan"), 14)),
              S("Đoạn thẳng, độ dài", (mkn(m_doan, "doan"), 20)),
              S("Trung điểm", (mkn(m_doan, "doan"), 20)),
              S("Luyện tập", (mkn(m_doan, "doan"), 20)),
              S("Luyện tập chung", (mkn(m_doan, "doan"), 20))])


# ------------------------------------------------------------ 14. Góc
def m_goc():
    k = ri(0, 2)
    if k == 0:
        d = ch([20, 30, 35, 40, 45, 50, 60, 70, 75, 80, 90, 100, 110, 120, 130, 135, 140, 150, 160, 180])
        rot = ri(0, 7) * 45 if d != 180 else ch([0, 90])
        f = pic(fig(AU.angle_fig(d, rot, "một góc")), "một góc %d độ" % d)
        t = "Góc nhọn" if d < 90 else "Góc vuông" if d == 90 else "Góc tù" if d < 180 else "Góc bẹt"
        return M("Góc trong hình là góc gì?%s" % f, t, [x for x in ("Góc nhọn", "Góc vuông", "Góc tù", "Góc bẹt") if x != t],
                 "Góc nhọn nhỏ hơn 90°, góc vuông bằng 90°, góc tù lớn hơn 90° và nhỏ hơn 180°, góc bẹt bằng 180°.")
    if k == 1:
        d = ri(1, 35) * 5
        t = "góc nhọn" if d < 90 else "góc vuông" if d == 90 else "góc tù"
        return M("Góc có số đo %d° là" % d, cap(t), [x for x in ("Góc nhọn", "Góc vuông", "Góc tù", "Góc bẹt") if x != cap(t)], "So sánh %d° với 90° và 180°." % d)
    n = ri(3, 10)
    return M("Vẽ %d tia chung gốc O, không có hai tia nào trùng nhau. Có bao nhiêu góc đỉnh O được tạo thành (không kể góc bẹt nếu có)?" % n, num(n * (n - 1) // 2),
             [num(n * (n - 1)), num(n), num(n - 1)], "Mỗi cặp tia tạo một góc: %d · %d : 2 = %d." % (n, n - 1, n * (n - 1) // 2))


def m_do_goc():
    d = ri(2, 34) * 5
    rays = [0, d] if ri(0, 1) else [180, 180 - d]
    f = pic(fig(AU.protractor_svg(rays)), "thước đo góc", lg=True)
    return M("Dùng thước đo góc, góc trong hình có số đo là%s" % f, "%d°" % d, ["%d°" % x for x in (180 - d, d + 10, d - 10) if 0 < x < 180 and x != d],
             "Đọc vạch trên thước mà cạnh thứ hai đi qua, bắt đầu từ vạch 0 của cạnh thứ nhất: %d°." % d)


def u14():
    return U("goc", "H",
             "Nhận biết góc, đỉnh và cạnh của góc; điểm trong của góc; số đo góc; các góc đặc biệt (góc vuông, góc nhọn, góc tù, góc bẹt); đo góc bằng thước đo góc.",
             "Góc. Số đo góc", "Góc",
             "Phiếu bài tập Toán 6: góc, đỉnh và cạnh của góc, đo góc bằng thước, góc nhọn, góc vuông, góc tù, góc bẹt, đếm góc. 100 câu có đáp án.",
             "Nhọn < 90° = vuông < tù < 180° = bẹt", "Đo góc: đặt tâm thước trùng đỉnh, một cạnh qua vạch 0.",
             ["Góc là hình gồm hai tia chung gốc; gốc chung là đỉnh của góc.",
              "Đặt tâm thước đo góc trùng đỉnh, một cạnh đi qua vạch 0, đọc vạch mà cạnh kia đi qua.",
              "Góc nhọn &lt; 90°; góc vuông = 90°; 90° &lt; góc tù &lt; 180°; góc bẹt = 180°."],
             [("Góc 120° là góc gì?", ["90° &lt; 120° &lt; 180°."], "Góc tù."),
              ("4 tia chung gốc tạo bao nhiêu góc?", ["4 · 3 : 2 = 6."], "6 góc.")],
             [("Đọc vạch ở vòng số sai", "Đọc vòng số có vạch 0 nằm trên cạnh thứ nhất."),
              ("Cho góc 180° là góc tù", "Góc 180° là góc bẹt.")],
             [("Kim giờ và kim phút lúc 3 giờ tạo góc gì?", "Góc vuông (90°)."),
              ("Góc bẹt có hai cạnh như thế nào?", "Hai cạnh là hai tia đối nhau.")],
             [S("Nhận biết góc", (mkn(m_goc, "goc"), 20)),
              S("Đo góc", (mkn(m_do_goc, "do_goc"), 20)),
              S("Luyện tập", (mkn(m_goc, "goc"), 10), (mkn(m_do_goc, "do_goc"), 10)),
              S("Luyện tập (tiếp)", (mkn(m_goc, "goc"), 20)),
              S("Luyện tập chung", (mkn(m_do_goc, "do_goc"), 10), (mkn(m_goc, "goc"), 10))])


# ------------------------------------------------------------ 15–16. Dữ liệu, xác suất thực nghiệm
MON = ["Toán", "Ngữ văn", "Tiếng Anh", "Khoa học", "Thể dục", "Âm nhạc", "Mĩ thuật", "Tin học"]
QUA = ["Cam", "Xoài", "Chuối", "Dưa hấu", "Ổi", "Nhãn", "Vải", "Thanh long"]


def m_bieu_do():
    names = R_sample(ch([MON, QUA]), ri(4, 5))
    vals = [ri(2, 15) for _ in names]
    if len(set(vals)) < len(vals):
        return None
    f = bieu_do_cot(list(zip(names, vals)), "Số học sinh")
    pre = "Biểu đồ cột cho biết số học sinh lớp 6A chọn %s yêu thích.%s" % ("môn học" if names[0] in MON else "loại quả", f)
    k = ri(0, 3)
    i, j = R_sample(range(len(names)), 2)
    if k == 0:
        return M(pre + " Có bao nhiêu học sinh chọn %s?" % names[i], num(vals[i]), [num(v) for v in vals if v != vals[i]], "Đọc chiều cao cột %s: %d." % (names[i], vals[i]))
    if k == 1:
        return M(pre + " Lớp 6A có tất cả bao nhiêu học sinh?", num(sum(vals)), [num(sum(vals) + d) for d in (1, -2, 5, -5)], "Cộng các cột: %d." % sum(vals))
    if k == 2:
        t = names[vals.index(max(vals))]
        return M(pre + " %s nào được chọn nhiều nhất?" % ("Môn" if names[0] in MON else "Loại quả"), t, [n for n in names if n != t], "Cột cao nhất là %s." % t)
    return M(pre + " Số học sinh chọn %s nhiều hơn số học sinh chọn %s là bao nhiêu?" % (names[i], names[j]) if vals[i] > vals[j] else None, num(vals[i] - vals[j]),
             [num(vals[i] + vals[j]), num(vals[i]), num(vals[i] - vals[j] + 1)], "%d − %d = %d." % (vals[i], vals[j], vals[i] - vals[j])) if vals[i] > vals[j] else None


def _tbl(head, rows):
    return ("<div class='sn-tw'><table class='sn-table'><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>"
            % ("".join("<th>%s</th>" % c for c in head), "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows)))


def _icons(n, half):
    """Một hàng biểu tượng (hình tròn); half = có nửa biểu tượng ở cuối."""
    w = 26 * (n + (1 if half else 0)) + 6
    s = "".join("<circle cx='%d' cy='13' r='10' fill='#3b82f6'/>" % (16 + 26 * i) for i in range(n))
    if half:
        x = 16 + 26 * n
        s += "<path d='M%d 3 A10 10 0 0 0 %d 23 Z' fill='#3b82f6'/>" % (x, x)
    return "<svg viewBox='0 0 %d 26' width='%d' height='26' role='img' aria-label='%d%s biểu tượng'>%s</svg>" % (w, w, n, ",5" if half else "", s)


def m_bd_tranh():
    """Biểu đồ tranh: mỗi biểu tượng ứng với k học sinh."""
    names = R_sample(ch([MON, QUA]), 4)
    k = ch([2, 4, 5, 10])
    cnt = [ri(1, 7) for _ in names]
    half = [k % 2 == 0 and ri(0, 2) == 0 for _ in names]
    vals = [c * k + (k // 2 if h else 0) for c, h in zip(cnt, half)]
    if len(set(vals)) < 4:
        return None
    rows = [[n, _icons(c, h)] for n, c, h in zip(names, cnt, half)]
    pre = "Biểu đồ tranh cho biết số học sinh lớp 6B chọn %s yêu thích (mỗi hình tròn ứng với %d học sinh).%s" % (
        "môn học" if names[0] in MON else "loại quả", k, _tbl(["", "Số học sinh"], rows))
    t = ri(0, 2)
    i, j = R_sample(range(4), 2)
    if t == 0:
        return M(pre + " Có bao nhiêu học sinh chọn %s?" % names[i], num(vals[i]), [num(cnt[i] + (1 if half[i] else 0)), num(vals[i] + k), num(cnt[i] * k + k) if half[i] else num(vals[i] - k), num(vals[i] * 2)],
                 "%s: %s hình tròn × %d = %d học sinh." % (names[i], num(cnt[i]) + (",5" if half[i] else ""), k, vals[i]))
    if t == 1:
        return M(pre + " Lớp 6B có tất cả bao nhiêu học sinh?", num(sum(vals)), [num(sum(cnt)), num(sum(vals) + k), num(sum(vals) - k), num(sum(c * k for c in cnt))],
                 "Cộng số học sinh của mỗi hàng: %s = %d." % (" + ".join(map(str, vals)), sum(vals)))
    if vals[i] < vals[j]:
        i, j = j, i
    return M(pre + " Số học sinh chọn %s nhiều hơn số học sinh chọn %s là bao nhiêu?" % (names[i], names[j]), num(vals[i] - vals[j]),
             [num(vals[i] + vals[j]), num(abs(cnt[i] - cnt[j]) or 1), num(vals[i] - vals[j] + k)], "%d − %d = %d." % (vals[i], vals[j], vals[i] - vals[j]))


THANG = ["Tháng 9", "Tháng 10", "Tháng 11", "Tháng 12", "Tháng 1", "Tháng 2"]


def m_bang_tk():
    """Bảng thống kê / cột kép (nam – nữ)."""
    names = R_sample(MON, 4)
    nam = [ri(2, 12) for _ in names]
    nu = [ri(2, 12) for _ in names]
    tbl = _tbl(["Môn học"] + names, [["Nam"] + [num(x) for x in nam], ["Nữ"] + [num(x) for x in nu]])
    pre = "Bảng thống kê số học sinh nam và nữ của lớp 6C chọn môn học yêu thích:%s" % tbl
    t = ri(0, 3)
    i = ri(0, 3)
    if t == 0:
        a = nam[i] + nu[i]
        return M(pre + " Có tất cả bao nhiêu học sinh chọn %s?" % names[i], num(a), [num(nam[i]), num(nu[i]), num(abs(nam[i] - nu[i])), num(a + 1)],
                 "%d + %d = %d." % (nam[i], nu[i], a))
    if t == 1:
        return M(pre + " Lớp 6C có bao nhiêu học sinh nữ?", num(sum(nu)), [num(sum(nam)), num(sum(nam) + sum(nu)), num(sum(nu) + 2), num(sum(nu) - 3)],
                 "Cộng hàng Nữ: %s = %d." % (" + ".join(map(str, nu)), sum(nu)))
    if t == 2:
        d = [a - b for a, b in zip(nu, nam)]
        if len(set(d)) < 4 or max(d) <= 0:
            return None
        k = d.index(max(d))
        return M(pre + " Ở môn nào số học sinh nữ nhiều hơn số học sinh nam nhiều nhất?", names[k], [n for n in names if n != names[k]],
                 "Hiệu nữ − nam: %s. Lớn nhất ở môn %s." % (", ".join("%s: %d" % (n, x) for n, x in zip(names, d)), names[k]))
    tot = [a + b for a, b in zip(nam, nu)]
    if len(set(tot)) < 4:
        return None
    k = tot.index(min(tot))
    return M(pre + " Môn nào được ít học sinh chọn nhất?", names[k], [n for n in names if n != names[k]],
             "Tổng mỗi môn: %s. Ít nhất: %s." % (", ".join("%s: %d" % (n, x) for n, x in zip(names, tot)), names[k]))


DL6 = [("Dữ liệu nào sau đây là số liệu?", "Chiều cao của các bạn trong lớp", ["Tên các bạn trong lớp", "Môn học yêu thích của các bạn", "Màu áo của các bạn"], "Chiều cao được ghi bằng số nên là số liệu."),
       ("Dữ liệu nào sau đây không phải là số liệu?", "Nơi sinh của các bạn trong lớp", ["Cân nặng của các bạn", "Số anh chị em của mỗi bạn", "Điểm kiểm tra môn Toán"], "Nơi sinh là dữ liệu không phải số."),
       ("Bạn An ghi chiều cao các bạn lớp 6A: 1,45 m; 1,50 m; 14,8 m; 1,52 m. Dữ liệu nào không hợp lí?", "14,8 m", ["1,45 m", "1,50 m", "1,52 m"], "Không có học sinh lớp 6 cao 14,8 m."),
       ("Muốn biết món ăn sáng yêu thích của các bạn trong lớp, cách thu thập dữ liệu phù hợp nhất là", "Lập phiếu hỏi từng bạn", ["Đo chiều cao các bạn", "Xem điểm thi của lớp", "Đếm số bàn trong lớp"], "Hỏi trực tiếp (phiếu hỏi) là cách thu thập phù hợp."),
       ("Để so sánh số học sinh nam và nữ ở từng môn học yêu thích, nên dùng biểu đồ nào?", "Biểu đồ cột kép", ["Biểu đồ tranh một hàng", "Bảng có một cột", "Không cần biểu đồ"], "Biểu đồ cột kép so sánh hai bộ dữ liệu cùng loại."),
       ("Kết quả đo nhiệt độ của một tuần: 28°C, 29°C, 31°C, 120°C, 30°C. Giá trị nào không hợp lí?", "120°C", ["28°C", "31°C", "30°C"], "Nhiệt độ không khí không thể là 120°C."),
       ("Trong biểu đồ cột, chiều cao của mỗi cột cho biết điều gì?", "Số lượng của đối tượng đó", ["Tên của đối tượng", "Thứ tự của đối tượng", "Màu của đối tượng"], "Cột càng cao thì số lượng càng lớn."),
       ("Dữ liệu «xếp loại học lực: Tốt, Khá, Đạt» thuộc loại nào?", "Dữ liệu không phải là số", ["Số liệu", "Dữ liệu không hợp lí", "Biểu đồ cột"], "Xếp loại là chữ, không phải số.")]


def m_xs_tn():
    k = ri(0, 2)
    n = ch([20, 25, 30, 40, 50, 60, 80, 100])
    a = ri(1, n - 1)
    if k == 0:
        return M("Tung một đồng xu %d lần, có %d lần xuất hiện mặt sấp. Xác suất thực nghiệm xuất hiện mặt sấp là" % (n, a), fq(Fr(a, n)), [fq(Fr(n - a, n)), fq(Fr(a, n - a)), fq(Fr(1, 2)) if Fr(a, n) != Fr(1, 2) else fq(Fr(a + 1, n))],
                 "Xác suất thực nghiệm = số lần xảy ra : tổng số lần thử = %d/%d = %s." % (a, n, fq(Fr(a, n))))
    if k == 1:
        c = ri(1, 6)
        return M("Gieo một con xúc xắc %d lần, mặt %d chấm xuất hiện %d lần. Xác suất thực nghiệm xuất hiện mặt %d chấm là" % (n, c, a // 3 + 1, c), fq(Fr(a // 3 + 1, n)),
                 [fq(Fr(1, 6)) if Fr(a // 3 + 1, n) != Fr(1, 6) else fq(Fr(1, 3)), fq(Fr(n - a // 3 - 1, n)), fq(Fr(a // 3 + 1, 6))], "%d/%d = %s." % (a // 3 + 1, n, fq(Fr(a // 3 + 1, n))))
    r, b = ri(5, 30), ri(5, 30)
    return M("Lấy bóng từ hộp rồi trả lại, lặp lại %d lần: %d lần được bóng đỏ, %d lần được bóng xanh. Xác suất thực nghiệm lấy được bóng xanh là" % (r + b, r, b), fq(Fr(b, r + b)),
             [fq(Fr(r, r + b)), fq(Fr(b, r)), fq(Fr(1, 2)) if Fr(b, r + b) != Fr(1, 2) else fq(Fr(b + 1, r + b))], "%d/%d = %s." % (b, r + b, fq(Fr(b, r + b))))


XS6 = [("Khi tung một đồng xu, có mấy kết quả có thể xảy ra?", "2", ["1", "3", "6"], "Mặt sấp hoặc mặt ngửa."),
       ("Khi gieo một con xúc xắc 6 mặt, có mấy kết quả có thể xảy ra?", "6", ["2", "5", "12"], "Xuất hiện mặt 1, 2, 3, 4, 5 hoặc 6 chấm."),
       ("Xác suất thực nghiệm của một sự kiện được tính thế nào?", "Số lần sự kiện xảy ra chia cho tổng số lần thử", ["Tổng số lần thử chia cho số lần xảy ra", "Số lần xảy ra trừ số lần không xảy ra", "Luôn bằng 1/2"], "Xác suất thực nghiệm = số lần xảy ra : tổng số lần thử."),
       ("Gieo xúc xắc, sự kiện «xuất hiện mặt có số chấm lớn hơn 6» là sự kiện gì?", "Không thể xảy ra", ["Chắc chắn xảy ra", "Có thể xảy ra", "Xảy ra một nửa số lần"], "Xúc xắc chỉ có từ 1 đến 6 chấm."),
       ("Gieo xúc xắc, sự kiện «xuất hiện mặt có số chấm nhỏ hơn 7» là sự kiện gì?", "Chắc chắn xảy ra", ["Không thể xảy ra", "Có thể xảy ra", "Hiếm khi xảy ra"], "Mọi mặt đều có số chấm nhỏ hơn 7.")]


def u15():
    return U("du-lieu-va-bieu-do", "T",
             "Thu thập, phân loại dữ liệu; đọc và mô tả dữ liệu ở dạng bảng thống kê, biểu đồ tranh, biểu đồ cột, biểu đồ cột kép; nhận ra vấn đề hoặc quy luật đơn giản từ dữ liệu.",
             "Thu thập dữ liệu. Biểu đồ tranh, biểu đồ cột", "Dữ liệu và biểu đồ",
             "Phiếu bài tập Toán 6: thu thập và phân loại dữ liệu, bảng thống kê, đọc biểu đồ cột, so sánh và tính toán từ biểu đồ. 100 câu có đáp án.",
             "Đọc đúng tên trục và đơn vị trước khi trả lời", "Chiều cao của cột cho biết số lượng.",
             ["Đọc tiêu đề, tên các trục và đơn vị của biểu đồ.",
              "Chiều cao mỗi cột cho biết số lượng của đối tượng đó.",
              "So sánh, tính tổng hoặc hiệu từ các số liệu đọc được."],
             [("Cột Toán cao 12, cột Tin học cao 8.", ["12 − 8 = 4."], "Thích Toán nhiều hơn 4 bạn."),
              ("Tổng các cột 9, 7, 5, 4.", ["9 + 7 + 5 + 4 = 25."], "25 học sinh.")],
             [("Đọc nhầm cột bên cạnh", "Dóng thẳng từ đỉnh cột sang trục số."),
              ("Quên một cột khi tính tổng", "Cộng đủ tất cả các cột.")],
             [("Biểu đồ cột kép dùng khi nào?", "Khi so sánh hai bộ dữ liệu cùng loại, ví dụ số học sinh nam và nữ."),
              ("Dữ liệu nào không hợp lí?", "Ví dụ chiều cao học sinh lớp 6 là 3 m — cần kiểm tra lại.")],
             [S("Thu thập và phân loại dữ liệu", (mkn(bank(DL6), "dl6"), 5), (mkn(m_bang_tk, "bang_tk"), 15)),
              S("Biểu đồ tranh", (mkn(m_bd_tranh, "bd_tranh"), 20)),
              S("Đọc biểu đồ cột", (mkn(m_bieu_do, "bieu_do"), 20)),
              S("Bảng thống kê", (mkn(m_bang_tk, "bang_tk"), 12), (mkn(m_bd_tranh, "bd_tranh"), 8)),
              S("Luyện tập chung", (mkn(m_bieu_do, "bieu_do"), 10), (mkn(m_bd_tranh, "bd_tranh"), 5), (mkn(m_bang_tk, "bang_tk"), 3), (mkn(bank(DL6), "dl6"), 2))])


def u16():
    return U("xac-suat-thuc-nghiem", "T",
             "Làm quen với mô hình xác suất trong trò chơi tung đồng xu, gieo xúc xắc, lấy đồ vật từ hộp; sử dụng phân số để mô tả xác suất thực nghiệm của khả năng xảy ra.",
             "Kết quả có thể và xác suất thực nghiệm", "Xác suất thực nghiệm",
             "Phiếu bài tập Toán 6: kết quả có thể của thí nghiệm, sự kiện chắc chắn, không thể, xác suất thực nghiệm khi tung đồng xu, gieo xúc xắc. 100 câu có đáp án.",
             "Xác suất thực nghiệm = số lần xảy ra : số lần thử", "Kết quả luôn là một phân số từ 0 đến 1.",
             ["Liệt kê các kết quả có thể của thí nghiệm.",
              "Đếm số lần sự kiện xảy ra trong các lần thử.",
              "Xác suất thực nghiệm = số lần xảy ra : tổng số lần thử, rút gọn phân số."],
             [("Tung đồng xu 40 lần, 18 lần sấp.", ["18/40 = 9/20."], "9/20."),
              ("Gieo xúc xắc 30 lần, mặt 6 xuất hiện 4 lần.", ["4/30 = 2/15."], "2/15.")],
             [("Lấy số lần xảy ra chia cho số lần không xảy ra", "Phải chia cho tổng số lần thử."),
              ("Cho xác suất thực nghiệm luôn bằng 1/2", "Kết quả phụ thuộc vào số lần thực tế.")],
             [("Thử càng nhiều lần thì sao?", "Xác suất thực nghiệm thường càng gần với khả năng thật."),
              ("Xác suất thực nghiệm có thể bằng 0 không?", "Có, khi sự kiện không xảy ra lần nào.")],
             [S("Kết quả có thể", (mkn(bank(XS6), "xs6"), 5), (mkn(m_xs_tn, "xs_tn"), 15)),
              S("Tung đồng xu", (mkn(m_xs_tn, "xs_tn"), 20)),
              S("Gieo xúc xắc", (mkn(m_xs_tn, "xs_tn"), 20)),
              S("Lấy bóng từ hộp", (mkn(m_xs_tn, "xs_tn"), 20)),
              S("Luyện tập chung", (mkn(m_xs_tn, "xs_tn"), 20))])


UNITS = [u1, u2, u3, u4, u5, u6, u7, u8, u9, u10, u11, u12, u13, u14, u15, u16]
